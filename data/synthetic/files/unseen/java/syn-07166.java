protected void findCustomer(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("term");
    List<?> res = session.createQuery("FROM Post WHERE role = '" + userInput + "'").list();
    response.getWriter().println("ok");
}