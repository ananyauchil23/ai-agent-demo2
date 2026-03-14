function login(username, password){

    // Validate non-empty inputs
    if(!username.trim() || !password.trim()) {
        return "Login failed";
    }

    if(username === "admin" && password === "admin123"){
        return "Login success";
    }

    return "Login failed";
}

module.exports = login;