protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("orderId");
    List<?> res = session.createQuery("FROM Payment WHERE status = '" + userInput + "'").list();
    response.getWriter().println("ok");
}