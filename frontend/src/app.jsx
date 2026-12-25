import React from "react"
import "./app.css";
function App(){
    function getstudent(){
        fetch("http://127.0.0.1:8000/")
        .then(result=>result.json())
        .then(data=>{
            let html="";
            data.data.forEach(s=>{
                html+=`
                <tr>
                <td>${s.student_id}</td>
                <td>${s.name}</td>
                <td>${s.age}</td>
                <td>${s.college}</td>
                <td><button data-id="${s.student_id}" class="deleteBtn">Delete </button></td>
                
                </tr>`;
            });
            document.getElementById("studentList").innerHTML=html;
            document.querySelectorAll(".deleteBtn").forEach(btn => {
    btn.onclick = () => {
        deletestudent(btn.dataset.id);
    };
});
        });
    }
    
function addstudent() {

    let id = document.getElementById("id").value;
    let name = document.getElementById("name").value;
    let age = document.getElementById("age").value;
    let college = document.getElementById("college").value;

    if (id === "" || name.trim() === "" || age === "" || college.trim() === "") {
        alert("Please fill all fields");
        return;
    }

    let student = {
        student_id: Number(id),
        name: name,
        age: Number(age),
        college: college
    };

    console.log("Student Data:", student);

    fetch("http://127.0.0.1:8000/student_data", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(student)
    })
    .then(response => response.json())
    .then(data => {

        alert(data.message);

        getstudent();

        document.getElementById("id").value = "";
        document.getElementById("name").value = "";
        document.getElementById("age").value = "";
        document.getElementById("college").value = "";

    })
    .catch(error => {
        console.log("Error:", error);
        alert("Student not added");
    });
}

    function deletestudent(id){
        fetch("http://127.0.0.1:8000/student_delete/"+id,{
            method:"DELETE"
        })
        .then(()=>{
            alert("student Delete");
            getstudent();
        });
    }
    return (
        <div>
            <h1> React first code</h1>
            <input id="id" placeholder="ID"/>
            <input id="name" placeholder="NAME"/>
            <input id="age" placeholder="AGE"/>
            <input id="college" placeholder="COLLEGE"/>
            <button onClick={addstudent}>Add Student</button>
            <h2> Student List</h2>
            <button onClick={getstudent}>Get Student</button>
            <table border="1">
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>NAME</th>
                        <th>AGE</th>
                        <th>COLLEGE</th>
                        <th>ACTION</th>
                    </tr>
                </thead>
                <tbody id="studentList"></tbody>
            </table>
            

        
        
        </div>
    );

}
export default App;