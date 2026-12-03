protected void filterPosts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("orderId");
    List<?> res = session.createQuery("FROM User WHERE category = '" + userInput + "'").list();
    response.getWriter().println("ok");
}