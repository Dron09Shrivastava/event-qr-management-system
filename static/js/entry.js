console.log("Entry Scanner Loaded");

const resultBox =
    document.getElementById("scanResult");

let processing = false;


// =========================
// PROCESS ENTRY
// =========================

async function processEntry(participantId){

    // PREVENT MULTIPLE SCANS

    if(processing) return;

    processing = true;

    try {

        const response = await fetch(
            "/api/checkin",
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

        // REFRESH ONLY AFTER MESSAGE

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
// CAMERA SCANNER
// =========================

function onScanSuccess(decodedText){

    processEntry(decodedText);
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

        processEntry(decodedText);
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