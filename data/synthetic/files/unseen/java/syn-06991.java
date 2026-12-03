protected void findItems(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String userInput = request.getParameter("code");
    Connection connection = DatabaseHelper.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO accounts (id) VALUES ('" + userInput + "')");
    st.executeBatch();
    response.getWriter().println("ok");
}