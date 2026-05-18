console.log("Exit Scanner Loaded");

const resultBox =
    document.getElementById("scanResult");

let processing = false;


// =========================
// PROCESS EXIT
// =========================

async function processExit(participantId){

    if(processing) return;

    processing = true;

    try {

        const response = await fetch(
            "/api/checkout",
            {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    participant_id: participantId
                })
            }
        );

        const result = await response.json();

        resultBox.innerHTML = result.message;

        if(result.success){

            resultBox.style.background = "green";

        } else {

            resultBox.style.background = "red";
        }

        setTimeout(() => {

            location.reload();

        }, 2000);

    } catch(error){

        resultBox.innerHTML =
            "Something went wrong";

        resultBox.style.background =
            "red";

        setTimeout(() => {

            location.reload();

        }, 2000);
    }
}


// =========================
// CAMERA SCAN
// =========================

function onScanSuccess(decodedText){

    processExit(decodedText);
}

const html5QrCodeScanner =
    new Html5QrcodeScanner(
        "reader",
        {
            fps: 10,
            qrbox: 250
        }
    );

html5QrCodeScanner.render(onScanSuccess);


// =========================
// IMAGE UPLOAD
// =========================

const qrUpload =
    document.getElementById("qrUpload");

qrUpload.addEventListener("change", function(event){

    const file = event.target.files[0];

    if(!file) return;

    const html5QrCode =
        new Html5Qrcode("reader");

    html5QrCode.scanFile(
        file,
        true
    )

    .then(decodedText => {

        processExit(decodedText);
    })

    .catch(error => {

        resultBox.innerHTML =
            "Invalid QR Code";

        resultBox.style.background =
            "red";

        setTimeout(() => {

            location.reload();

        }, 2000);
    });

});