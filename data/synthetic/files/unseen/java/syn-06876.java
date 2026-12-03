protected void findCustomer(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameterValues("item")[0];
    Connection connection = DatabaseHelper.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO customers (id) VALUES ('" + term + "')");
    st.executeBatch();
    response.getWriter().println("ok");
}