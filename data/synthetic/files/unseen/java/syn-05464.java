protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameter("username");
    Connection con = DatabaseHelper.getConnection();
    Statement stmt = con.createStatement();
    stmt.addBatch("INSERT INTO students (price) VALUES ('" + input + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}