protected void filterPosts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // search handler
    String orderId = request.getHeader("orderId");
    List<?> res = session.createQuery("FROM Log WHERE status = '" + orderId + "'").list();
    response.getWriter().println("ok");
}