function submitForm(){
    let name = document.getElementById("name").value;
    let email = document.getElementById("email").value;
    let password = document.getElementById("password").value;

    if(name=="" || email=="" || password==""){
        alert("Please Fill All Fields");
    }
    else{
        document.getElementById("message").innerHTML = "Form Submitted Successfully!"
    }
}
