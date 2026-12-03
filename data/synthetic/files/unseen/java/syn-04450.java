protected void search(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String status = request.getParameter("status");
    Connection connection = DatabaseHelper.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO orders (code) VALUES ('" + status + "')");
    st.executeBatch();
    response.getWriter().println("ok");
}