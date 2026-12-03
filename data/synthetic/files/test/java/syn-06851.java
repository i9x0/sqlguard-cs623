protected void search(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("category");
    Connection connection = dataSource.getConnection();
    Statement st = connection.createStatement();
    ResultSet rs = st.executeQuery("SELECT * FROM employees WHERE dept = '" + userInput + "'");
    response.getWriter().println("ok");
}