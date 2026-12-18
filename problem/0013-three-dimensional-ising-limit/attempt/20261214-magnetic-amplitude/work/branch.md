# 稀疏支撑的边界消息只需保留到二阶

使用[数字选站 (1)–(5)](digit.md)的记号及上游输入。先给复参数版本，之后分别处理正实场和首个虚零点。$\Pi_j$ 为本层外格面上的零场预测，$q_j$ 是每枚指定格点所分到的平均远端磁荷。记
$$
       Y_j=\Pi_j S_j,\qquad D_j^{(2)}=\tfrac12\Pi_j(S_j^2-E S_j^2).
$$
二者的上确界分别至多 $C_m a_j$ 和 $C_m a_j^2$，由[数字稿 (4)](digit.md)对正实参数取零处系数即得。对非零 $q_j$ 令
$$
      z_j=a_j |q_j|,\qquad
       e_j=\frac{\|U_j-q_jY_j\|_\infty}{z_j},\qquad
       d_j=\frac{\|V_j-q_j^2 D_j^{(2)}\|_\infty}{z_j^2}.
$$

## 真实递推的不变量

对任一固定大上盖 $M$，存在 $j_0$ 及足够小的 $\epsilon>0$，使当 $j\ge j_0$、$Z_j\ne0$、$0<z_j<\epsilon$、$e_j,d_j\le M$ 时，必有 $Z_{j+1}\ne0$、$q_{j+1}\ne0$，且
$$
 \boxed{\begin{aligned}
         e_{j+1}&\le \tfrac12 e_j+C_M z_j^2,\\
         d_{j+1}&\le \tfrac12 d_j+C_M(e_j+z_j^2),\\
         q_{j+1}/q_j&=1-\gamma_j a_j^2 q_j^2
                               +O_M(z_j^2(e_j+d_j+z_j^2)).
 \end{aligned}}                                                       \tag{1}
$$
此处 $m$ 已固定充分大，$C_M$ 也依赖 $m$。第三行的 $\gamma_j$ 是[数字稿 (1)](digit.md)的**真实零源三次系数差**。若 $m$ 不大而下一层仍留足外壳，亦可通过合并连续数步求压缩；下文只用充分大的 $m$。

为证，令
$$
       \mathscr L_j F=\Pi_{j+1}\sum_{l<m}F^{(l)}
$$
是单块线性项，平移按数字稿。若 $F$ 翻号奇、$\ell(F)=0$，由[有号投影 (3)][odd]及其 (1)，
$$
   \|\mathscr L_j F\|_\infty
        \le C m (g_{r_{j+1}}/g_{r_j})(r_j/r_{j+1})^\zeta\|F\|_\infty .
                                                                    \tag{2}
$$
若 $F$ 翻号偶且中心化，[偶混合 (1)–(2)][even]给同样的上盖，右侧的二点根比可平方。每一子端的中心相对父盒半宽的距离至多 $2/K$，所以可先向自己中心的半宽 $r_{j+1}/3$ 盒外预测，再向父面预测。各个固定比例常数和 $C$ 可独立于 $m$ 选取。对复值分开实虚即可。固定 $m$ 再送 $j$ 至无穷，半径比趋于 $1/b$，$g_{r_{j+1}}/g_{r_j}\to1/m$。故先选 $m$ 充分大，再选 $j_0$，两种情形的上盖系数均可压到 $1/4$ 以下。压缩只用在零磁荷的奇余项或居中的偶项，不用在全部奇读数。

以 $U_l,V_l$ 表子端的平移，省略层号。设 $n_2=\sum_{l<k} E U_l U_k$。展开[数字稿 (5)](digit.md)得
$$
 \begin{split}
   E\prod_l W_j^{(l)}&=1+n_2+O_M(z_j^4),\\
   U_{j+1}
     &=\mathscr L_j U_j+\mathscr N_j(U_j,V_j)+O_M(z_j^5),\\
   V_{j+1}
     &=\mathscr L_j V_j+\mathscr B_j(U_j,U_j)+O_M(z_j^4),              \tag{3}\\
   \mathscr N_j(U_j,V_j)
     &=\Pi_{j+1}\left(\sum_{l\ne k}U_l V_k+
                                 \sum_{l<k<p}U_l U_k U_p\right)
                                                   -n_2\mathscr L_j U_j,\\
    \mathscr B_j(U_j,U_j)&=\Pi_{j+1}\sum_{l<k}U_l U_k-n_2 .
 \end{split}
$$
这些余量均按上确界计算。第一行使下一层分母非零。对第二行取 $\ell/N_{j+1}$，因 $|\ell(F)|/N_{j+1}\le C_m\|F\|_\infty/a_{j+1}$，先知 $q_{j+1}/q_j=1+O_M(z_j^2)$。又在零处对 (3) 取 Taylor 系数，恰有
$$
 \begin{split}
     Y_{j+1}&=\mathscr L_j Y_j,\\
     D_{j+1}^{(2)}&=\mathscr L_j D_j^{(2)}+\mathscr B_j(Y_j,Y_j),\\
     \ell(\mathscr N_j(Y_j,D_j^{(2)}))/N_{j+1}
                       &=-(p_{j+1}-p_j)=-\gamma_j a_j^2 .
 \end{split}
$$
末式只取零源三阶，$\mathscr L_j$ 的三阶贡献在差中已消去。将 $\mathscr N_j$ 的输入换为 $q_jY_j,q_j^2D_j^{(2)}$，误差至多 $C_M z_j^3(e_j+d_j)$，给 (1) 末式。

将前两式分别乘 $q_j,q_j^2$，从 (3) 相减。奇线性余项的磁荷严格为零，偶余项居中。$\mathscr B_j$ 只付 $C_M z_j^2 e_j$，把输出处的 $q_j$ 改为 $q_{j+1}$ 分别付 $O_M(z_j^3),O_M(z_j^4)$。用 (2) 及 $z_{j+1}/z_j=(a_{j+1}/a_j)(1+O_M(z_j^2))$，即得 (1) 的前两行。

## 正场解

对实 $u\in(0,\infty]$，[数字稿 (3)–(4)](digit.md)先给统一 $M$ 和 $z_j\to0$。由 (1) 先 $e_j\to0$，再 $d_j\to0$，均对全部实剂量一致。于是
$$
   \boxed{\displaystyle
        q_{j+1}(u)^{-2}-q_j(u)^{-2}
                              =(2\Gamma_m+o(1))\,a_j^2.}            \tag{4}
$$
若 $H_n\to\infty$，求和得
$$
       q_n(u)^{-2}=(\tanh u)^{-2}+2\Gamma_m H_n+o(H_n)
                                 \quad (0<u\le\infty)               \tag{5}
$$
仍一致。任意有限个初始档的倒平方差只花常数，见数字稿。如果 $\sum a_j^2<\infty$，则对每一 $u>0$（含硬钉），$q_n(u)$ 单调趋于 $q_\infty(u)>0$，且
$$
        q_\infty(u)^{-2}-q_n(u)^{-2}
                         \sim 2\Gamma_m\sum_{j\ge n} a_j^2           \tag{6}
$$
亦对全段一致。后一种情形不将任意固定剂量替换为弱场，也没有令有限和丢失初始贡献。

## 小复数的统一范围

若 $H_n\to\infty$，置 $B_n=2\Gamma_m H_n$。对任意 $0<c<1$，当 $n$ 充分大时，
$$
    \boxed{\displaystyle
       Z_n(z/\sqrt{B_n})\ne0,\qquad
          \sqrt{B_n}\,q_n(z/\sqrt{B_n})
                    \longrightarrow z(1+z^2)^{-1/2}
                     \quad (|z|\le c).}                              \tag{7}
$$
取零处为一的平方根分支。若 $\sum a_j^2<\infty$，所有 $Z_n$ 共同有一个半径严格正的无零复盘。

证明。$H_n\to\infty$ 时
$$
                  \max_{j\le n} a_j^2/H_n\longrightarrow0 ,
$$
这是[数字稿 (3) 末](digit.md)的 $a_j^2/H_j\to0$ 对尾部一致，再支付有限个初始项。取 $v=z/\sqrt{B_n}$，先设 $z\ne0$。固定初始若干层，在 $v\to0$ 时各 $q_j/v\to1$，$e_j,d_j=O(|v|^2)$，由有限 Taylor 即得。用归纳上界
$$
               |q_j(v)|\le K_c|v|,\qquad
               K_c=2(1-c^2)^{-1/2}.
$$
只要到当前层的上界成立，$z_j$ 一致为 $o(1)$，取 (1) 的 $M=1$。逐行几何求和，$e_j,d_j$ 在这段上一致 $o(1)$，没有达到一的首次退出。下一层分母不为零，且
$$
       q_{j+1}^{-2}=q_j^{-2}+2\gamma_j a_j^2+o(1)a_j^2.
$$
由 (1) 和[数字稿 (1)](digit.md)，对全部已传层连同多传的一层有
$$
             v^2/q_i(v)^2=1+z^2 H_i/H_n+o(1).
$$
这里有限初段的误差乘 $v^2$，$\gamma_j-\Gamma_m$ 按 $a_j^2/H_n$ 求和。右侧模至少 $1-c^2-o(1)$，归纳上盖得以严格恢复。于是直达 $i=n$。取解析平方根，由零点处 $v/q_n(v)\to1$ 确定分支，得 (7) 的一致收敛。$z=0$ 用延拓。

若 $H_\infty<\infty$，改在 $0<|v|\le v_0$ 用 $K=2$。$a_j$ 有界，故所有 $z_j\le C v_0$，用 $M=1$ 同样保持小误差。相邻倒平方差至多 $C a_j^2$，乘 $|v|^2$ 后全程至多 $C v_0^2 H_\infty$，取 $v_0$ 充分小完成归纳。初始有限层可先单独缩小 $v_0$。得到所说共同无零盘。

[odd]: ../../20261211-scale-rigidity/response/addition.md
[even]: ../../20261211-tangent-uniqueness/thermal/rank.md
