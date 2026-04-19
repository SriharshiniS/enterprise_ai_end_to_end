let token = "";

async function login() {
    let res = await fetch("http://127.0.0.1:8000/login");
    let data = await res.json();
    token = data.token;
    document.getElementById("token").innerText = token;
}

async function predict() {
    let f1 = document.getElementById("f1").value;
    let f2 = document.getElementById("f2").value;

    let res = await fetch("http://127.0.0.1:8000/v1/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "authorization": token
        },
        body: JSON.stringify({
            feature1: Number(f1),
            feature2: Number(f2)
        })
    });

    let data = await res.json();
    document.getElementById("result").innerText = JSON.stringify(data);
}

async function uploadFile() {
    let file = document.getElementById("fileInput").files[0];

    let formData = new FormData();
    formData.append("file", file);

    let res = await fetch("http://127.0.0.1:8000/upload", {
        method: "POST",
        body: formData
    });

    let data = await res.json();
    alert("Uploaded " + data.rows + " rows");
}