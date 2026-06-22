document.addEventListener('DOMContentLoaded', () => {
    const dropzone = document.getElementById('dropzone');
    const fileInput = document.getElementById('fileInput');
    const uploadStatus = document.getElementById('uploadStatus');
    const queryInput = document.getElementById('queryInput');
    const sendBtn = document.getElementById('sendBtn');
    const micBtn = document.getElementById('micBtn');
    const chatHistory = document.getElementById('chatHistory');
    const difficultySelect = document.getElementById('difficultySelect');
    const composerTemplate = document.getElementById('composerTemplate');

    // --- File Upload Logic ---
    dropzone.addEventListener('click', () => fileInput.click());

    dropzone.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropzone.classList.add('dragover');
    });

    dropzone.addEventListener('dragleave', () => {
        dropzone.classList.remove('dragover');
    });

    dropzone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropzone.classList.remove('dragover');
        if (e.dataTransfer.files.length > 0) {
            handleFileUpload(e.dataTransfer.files[0]);
        }
    });

    fileInput.addEventListener('change', (e) => {
        if (e.target.files.length > 0) {
            handleFileUpload(e.target.files[0]);
        }
    });

    async function handleFileUpload(file) {
        if (!file.name.endsWith('.pdf')) {
            uploadStatus.textContent = '❌ Please upload a PDF file.';
            uploadStatus.style.color = 'var(--accent-danger)';
            return;
        }

        uploadStatus.innerHTML = '<span class="loading-dots">Uploading and Ingesting</span>';
        uploadStatus.style.color = 'var(--text-muted)';

        const formData = new FormData();
        formData.append('file', file);

        try {
            const response = await fetch('/api/v1/upload', {
                method: 'POST',
                body: formData
            });
            const data = await response.json();
            
            if (response.ok) {
                uploadStatus.innerHTML = '✅ Document ready!';
                uploadStatus.style.color = 'var(--accent-success)';
                appendMessage('system', `Successfully learned from **${file.name}**. You can now ask me questions!`);
            } else {
                uploadStatus.innerHTML = `❌ Error: ${data.detail}`;
                uploadStatus.style.color = 'var(--accent-danger)';
            }
        } catch (error) {
            uploadStatus.innerHTML = '❌ Network Error.';
            uploadStatus.style.color = 'var(--accent-danger)';
        }
    }

    // --- Chat Logic ---
    sendBtn.addEventListener('click', handleQuery);
    queryInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') handleQuery();
    });

    // --- Audio Recording Logic ---
    let mediaRecorder = null;
    let audioChunks = [];
    let isRecording = false;

    micBtn.addEventListener('click', async () => {
        if (!isRecording) {
            // Start recording
            try {
                const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
                mediaRecorder = new MediaRecorder(stream);
                audioChunks = [];
                
                mediaRecorder.addEventListener('dataavailable', event => {
                    audioChunks.push(event.data);
                });
                
                mediaRecorder.addEventListener('stop', async () => {
                    const audioBlob = new Blob(audioChunks, { type: 'audio/webm' });
                    stream.getTracks().forEach(track => track.stop());
                    
                    // Show processing status
                    queryInput.placeholder = "Processing audio...";
                    queryInput.disabled = true;

                    const formData = new FormData();
                    formData.append("audio", audioBlob, "recording.webm");

                    try {
                        const response = await fetch("/api/v1/transcribe", {
                            method: "POST",
                            body: formData
                        });
                        const result = await response.json();
                        // Find the text in the response (depends on the specific API structure)
                        let text = result.text || result.output || result.result || result.transcription || JSON.stringify(result);
                        if (typeof text === 'object') {
                            // in case it's nested
                            text = Object.values(text)[0] || "Could not parse transcription";
                        }
                        
                        queryInput.value = text;
                    } catch (err) {
                        console.error("ASR Error:", err);
                        alert("Error contacting the speech-to-text API.");
                    } finally {
                        queryInput.placeholder = "Explain Normalization in DBMS...";
                        queryInput.disabled = false;
                        queryInput.focus();
                    }
                });

                mediaRecorder.start();
                isRecording = true;
                micBtn.classList.add('recording');
                queryInput.placeholder = "Listening... Click mic to stop.";
            } catch (err) {
                console.error("Error accessing microphone", err);
                alert("Microphone access denied or unavailable.");
            }
        } else {
            // Stop recording
            if (mediaRecorder && mediaRecorder.state !== "inactive") {
                mediaRecorder.stop();
            }
            isRecording = false;
            micBtn.classList.remove('recording');
        }
    });

    async function handleQuery() {
        const query = queryInput.value.trim();
        if (!query) return;

        const difficulty = difficultySelect.value;
        queryInput.value = '';
        
        appendMessage('user', query);
        const loadingId = appendMessage('system', '<span class="loading-dots">Thinking</span>', true);

        try {
            const response = await fetch('/api/v1/query', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ query, difficulty })
            });
            
            const result = await response.json();
            document.getElementById(loadingId).remove();
            
            if (response.ok && result.status === 'success') {
                renderComposerOutput(result.data);
            } else {
                appendMessage('system', `Error generating response: ${result.detail || 'Unknown error'}`);
            }
        } catch (error) {
            document.getElementById(loadingId).remove();
            appendMessage('system', 'Network error while contacting the API server.');
        }
    }

    function appendMessage(sender, content, isLoading = false) {
        const id = 'msg-' + Date.now();
        const msgDiv = document.createElement('div');
        msgDiv.className = `message ${sender === 'user' ? 'user-msg' : 'system-msg'}`;
        msgDiv.id = id;

        const icon = sender === 'user' ? 'fa-user' : 'fa-robot';
        
        // Parse markdown if it's string content
        let parsedContent = content;
        if (typeof content === 'string' && !isLoading) {
            parsedContent = marked.parse(content);
        }

        msgDiv.innerHTML = `
            <div class="avatar"><i class="fa-solid ${icon}"></i></div>
            <div class="content">${parsedContent}</div>
        `;
        
        chatHistory.appendChild(msgDiv);
        chatHistory.scrollTop = chatHistory.scrollHeight;
        return id;
    }

    function renderComposerOutput(data) {
        const id = 'msg-' + Date.now();
        const msgDiv = document.createElement('div');
        msgDiv.className = 'message system-msg';
        msgDiv.id = id;
        
        const templateNode = composerTemplate.content.cloneNode(true);
        
        templateNode.querySelector('.module-title').textContent = data.topic;
        templateNode.querySelector('.difficulty-badge').textContent = `Level: ${data.difficulty}`;
        templateNode.querySelector('.confidence-badge').textContent = `Confidence: ${data.confidence_score}%`;
        
        templateNode.querySelector('.explanation-text').innerHTML = marked.parse(data.explanation || 'No explanation generated.');
        templateNode.querySelector('.analogy-text').innerHTML = marked.parse(data.analogy || 'No analogy provided.');
        templateNode.querySelector('.visual-text').innerHTML = marked.parse(data.visual_understanding || 'No visual description provided.');
        
        const examplesList = templateNode.querySelector('.examples-list');
        (data.examples || []).forEach(ex => {
            const li = document.createElement('li');
            li.innerHTML = marked.parseInline(ex);
            examplesList.appendChild(li);
        });

        const mistakesList = templateNode.querySelector('.mistakes-list');
        (data.common_mistakes || []).forEach(mistake => {
            const li = document.createElement('li');
            li.innerHTML = marked.parseInline(mistake);
            mistakesList.appendChild(li);
        });

        const quizContainer = templateNode.querySelector('.quiz-container');
        (data.quiz || []).forEach((q, idx) => {
            if(q && q.question) {
                const card = document.createElement('div');
                card.className = 'quiz-card';
                card.innerHTML = `<p>Q${idx+1}: ${q.question}</p><ul>${(q.options||[]).map(opt => `<li>${opt}</li>`).join('')}</ul><p style="color:var(--accent-success);font-size:0.85rem;">Answer: ${q.answer}</p>`;
                quizContainer.appendChild(card);
            }
        });

        const contentDiv = document.createElement('div');
        contentDiv.className = 'content';
        contentDiv.style.width = '100%';
        contentDiv.appendChild(templateNode);
        
        msgDiv.innerHTML = `<div class="avatar"><i class="fa-solid fa-robot"></i></div>`;
        msgDiv.appendChild(contentDiv);
        
        chatHistory.appendChild(msgDiv);
        chatHistory.scrollTop = chatHistory.scrollHeight;
    }
});
