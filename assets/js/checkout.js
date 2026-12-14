const stripePublicKey = JSON.parse(document.getElementById("id_stripe_public_key").textContent);
const clientSecret = JSON.parse(document.getElementById("id_client_secret").textContent);
const stripe = Stripe(stripePublicKey);
const elements = stripe.elements();

const card = elements.create("card", {
    hidePostalCode: true,
    style: {
        base: {
            fontSize: "16px",
            color: "#10261f",
        },
    },
});
card.mount("#card-element");

const cardErrors = document.getElementById("card-errors");
card.addEventListener("change", function (event) {
    if (event.error) {
        cardErrors.textContent = event.error.message;
    } else {
        cardErrors.textContent = "";
    }
});

const form = document.getElementById("payment-form");
const submitButton = document.getElementById("submit-button");
const payText = submitButton.textContent;

form.addEventListener("submit", function (event) {
    event.preventDefault();
    submitButton.disabled = true;
    submitButton.textContent = "Processing...";
    card.update({ disabled: true });

    stripe.confirmCardPayment(clientSecret, {
        payment_method: {
            card: card,
            billing_details: {
                name: document.getElementById("id_full_name").value.trim(),
                email: document.getElementById("id_email").value.trim(),
                phone: document.getElementById("id_phone_number").value.trim(),
            },
        },
    }).then(function (result) {
        if (result.error) {
            cardErrors.textContent = result.error.message;
            submitButton.disabled = false;
            submitButton.textContent = payText;
            card.update({ disabled: false });
        } else if (result.paymentIntent.status === "succeeded") {
            form.submit();
        }
    });
});
