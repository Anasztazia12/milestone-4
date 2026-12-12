const stripePublicKey = JSON.parse(document.getElementById("id_stripe_public_key").textContent);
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
