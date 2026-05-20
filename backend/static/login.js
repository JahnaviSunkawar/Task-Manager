async function login() {

    const username =
    document.getElementById("username").value;

    const password =
    document.getElementById("password").value;

    try {

        const res = await fetch("/login", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                username: username,
                password: password
            })
        });

        const data = await res.json();

        if (res.ok) {

            window.location.href = "/dashboard";

        } else {

            alert(data.message);
        }

    } catch(error) {

        alert("Login Failed");
    }
}