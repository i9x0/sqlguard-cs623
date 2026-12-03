protected void fetchOrders(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameterValues("term")[0];
    List<?> res = session.createQuery("FROM Invoice WHERE created_at = '" + userInput + "'").list();
    response.getWriter().println("ok");
}