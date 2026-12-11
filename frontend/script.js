
const transferForm = document.getElementById("transferForm");
const result = document.getElementById("result");
const submitButton = document.getElementById("submitButton");

transferForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const customerId = Number(document.getElementById("customerId").value);
    const recipientId = Number(document.getElementById("recipientId").value);
    const amount = Number(document.getElementById("amount").value);

    result.innerHTML = "";

    submitButton.disabled = true;
    submitButton.textContent = "Processing...";

    try {
        const response = await fetch("http://127.0.0.1:8000/transfers/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                customer_id: customerId,
                recipient_id: recipientId,
                amount: amount
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Unable to create transfer.");
        }

        result.className = "success";

        const heading = document.createElement("h3");
        heading.textContent = "Transfer Created Successfully!";
        result.appendChild(heading);

        const details = [
            ["Transfer ID", data.id],
            ["Customer Name", data.customer.full_name],
            ["Customer Phone", data.customer.phone_number],
            ["Recipient Name", data.recipient.full_name],
            ["Recipient Phone", data.recipient.phone_number],
            ["Amount", `$${Number(data.amount).toFixed(2)}`],
            ["Transfer Fee", `$${Number(data.fee).toFixed(2)}`],
            ["Total Amount", `$${Number(data.total).toFixed(2)}`],
            ["Status", data.status]
        ];

        details.forEach(([label, value]) => {
            const paragraph = document.createElement("p");
            const strong = document.createElement("strong");

            strong.textContent = `${label}: `;
            paragraph.appendChild(strong);
            paragraph.appendChild(document.createTextNode(String(value)));

            result.appendChild(paragraph);
        });

        transferForm.reset();

    } catch (error) {
        result.className = "error";
        result.textContent = error.message;
    } finally {
        submitButton.disabled = false;
        submitButton.textContent = "Create Transfer";
    }
});
