protected void listProducts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameter("uid");
    Connection connection = dataSource.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO products (id) VALUES ('" + input + "')");
    st.executeBatch();
    response.getWriter().println("ok");
}