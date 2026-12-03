protected void getInvoice(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("orderId");
    Connection conn = dataSource.getConnection();
    if (!Arrays.asList("category", "price", "id").contains(userInput)) {
        throw new IllegalArgumentException("bad sort column");
    }
    ResultSet rs = conn.createStatement().executeQuery("SELECT * FROM employees ORDER BY " + userInput);
    response.getWriter().println("ok");
}