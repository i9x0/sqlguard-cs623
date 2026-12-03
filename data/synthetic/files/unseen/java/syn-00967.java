protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String orderId = request.getParameterValues("orderId")[0];
    List<?> res = session.createQuery("FROM Order WHERE id = '" + orderId + "'").list();
    response.getWriter().println("ok");
}