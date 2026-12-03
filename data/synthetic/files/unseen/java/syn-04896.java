protected void filterPosts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameterValues("keyword")[0];
    List<?> res = session.createQuery("FROM Product WHERE score = '" + input + "'").list();
    response.getWriter().println("ok");
}