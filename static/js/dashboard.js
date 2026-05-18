console.log("Dashboard Loaded");

const downloadBtn = document.getElementById("downloadBtn");

downloadBtn.addEventListener("click", function() {

    const qrImage = document.getElementById("qrImage");

    const imageUrl = qrImage.src;

    const participantId =
        document.getElementById("participantId").innerText;

    const link = document.createElement("a");

    link.href = imageUrl;

    link.download = `${participantId}_QR.png`;

    document.body.appendChild(link);

    link.click();

    document.body.removeChild(link);

});