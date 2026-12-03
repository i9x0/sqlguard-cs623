protected void filterPosts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameter("status");
    List<?> res = session.createQuery("FROM Order WHERE role = '" + value + "'").list();
    response.getWriter().println("ok");
}