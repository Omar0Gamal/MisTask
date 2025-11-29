$mongoshPath = "mongosh"

$aggregation = @'
db.Students.aggregate([
    {
        $lookup: {
            from: "Teachers",
            localField: "teacher_id",
            foreignField: "_id",
            as: "TeacherInfo"
        }
    }
]).forEach(printjson);
'@

& $mongoshPath TaskDB --eval $aggregation

Read-Host "Press Enter to exit"
