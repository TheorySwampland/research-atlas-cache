# 给出疏分区记录以后的协方差传递

取[全偶最优混合 (1)](line-even.md)及[小盒偏置 (3)–(4)](fold-bias.md)。在以线上同一点为心的同心球面之间传递。保留自旋全反号偶、$M$ 偶空间，$M$ 及半周转动 $U$ 见[同侧两腿](fold-hit.md)。在第 $i$ 层上分为常数和中心化部分，后者记 $\mathcal H_i$。对两层 $i<j$ 以 $P_{ij}$ 记中心化传递，从较小半径 $r_i$ 到较大半径 $r_j$。二次算子范数满足
$$
                        \|P_{ij}\|\le C(r_i/r_j)^2 .                        \tag{1}
$$
取固定大倍率的等比层。可按 $U$ 再分成两支 $+,-$。全稿只在原格的等幅度直线工作。

在层 $i,j$ 之间放 $n$ 份[偏置稿](fold-bias.md)的记录。每份用一枚小盒 $J$，中心在 $(0,s+1/2,0)$，$x$ 取关于零对称的半整数，半宽 $h=\lfloor \rho s\rfloor$，$0<\rho\ll1$。这与[偏置式 (4)](fold-bias.md)只差将中心移动半格，仍选 $z=(1/2,s+1/2,0)$ 定义磁荷。记录为盒中全部 $d_i$，在 $U$ 下映成同盒反射后的互补图样。取统一的固定倍率 $B>1$，在各自的 $s/B,Bs$ 附近取两枚等比层夹住该记录，称为该段的左、右层。全部空档，即前端至第一左层、各右层至下一左层、末右层至后端的半径比至少 $L$。$B$ 先固定，$L$ 可取任意大。

## 单段的减项

先只看一份记录 $Y$ 和它的左右层。$p(y)=\Pr(Y=y)$，在左右层配对之间插入 $\mathbf1_{Y=y}/p(y)$，得一个算子 $T(y)$。本页以行表示输出，输入为左层函数。写作
$$
          T(y)=\begin{pmatrix}1&a(y)^*\\ b(y)&B(y)\end{pmatrix},
          \quad
          E_{p} T(y)=\begin{pmatrix}1&0\\0&P\end{pmatrix},
          \qquad \Lambda=E_p\, b(y)a(y)^* .                                 \tag{2}
$$
此处 $P$ 为本小段的普通中心化传递，$B(y)$ 与夹层倍率 $B$ 无关。按[疏档 (5)](fold-sparse.md)的图样比较，给两层记录后 $Y=y$ 的概率至多 $C p(y)$，所以 $T(y)$ 算子范数一致有界。$a,b$ 分别表示给 $Y$ 后两端中心化函数的条件均值泛函。给定 $Y$ 后两层仍有 $M$ 及全局翻号对称。$\Lambda$ 按 $U$ 分块，因为 $Y$ 的整份资料在 $U$ 下不变。

置 $\lambda_s=(q_s/q_h)^2$，$s$ 对给定 $\rho$ 充分大。存在 $\gamma>0$ 使
$$
   \boxed{\begin{aligned}
       \|\Lambda^+\|&\le C\lambda_s\rho^\gamma,\\
       \langle\Lambda^- f,g\rangle
         &=\tau_s E[fZ_s]E[g Z_s]
                    +O(\lambda_s\rho^\gamma\|f\|_2\|g\|_2),\qquad
                  c\lambda_s\le\tau_s\le C\lambda_s ,
   \end{aligned}}                                                           \tag{3}
$$
$f,g$ 分别在左右层的 $U$ 奇中心化实空间，$Z_s$ 如[同侧两腿](fold-hit.md)。这里 $\Lambda$ 在不同层之间，不要求它在某一识别下正半定。

证明沿用[偏置稿的两盒展开 (4)](fold-bias.md)。以 $\pi_d$ 表两份独立普通磁格的逐站积边际，$\mathcal Y$ 为该页 (3) 的两磁荷条件积，$p_0$ 为真实分区相对 $\pi_d$ 的密度。对任一左层中心化读数 $f$，
$$
       E[f\mid Y=y]=
       E[f d_z]\,\mathcal Y(y)/p_0(y)
                                      +O((q_s/q_h)\rho^\gamma\|f\|_2).
$$
因为 $f$ 在两枚完整正图的局部壁外，给两壁的展开余项只需乘 $E|f|$。右层同理。若 $f$ 为 $U$ 奇，$E[f d_z]=q_s E[f Z_s]$。若为 $U$ 偶，$E[f d_z]=E[f(d_z-d_{z'})]/2$，按[两近点的比较](fold-bias.md#四分之一转动)至多 $C q_s s^{-\zeta}\|f\|_2$。可以先使 $s$ 大于 $1/\rho$。所以 (3) 成立，$\tau_s=q_s^2\int\mathcal Y^2/p_0\,d\pi_d$，两侧界由该稿 (3) 给出。

## 给定全部记录后的传递

令 $\mathcal A$ 是这些 $Y$ 的联合资料。对 $f\in\mathcal H_i,g\in\mathcal H_j$，记
$$
                      \mathcal R(f,g)= E\operatorname{Cov}(f,g\mid\mathcal A).
$$
在真实的从 $i$ 到 $j$ 的传递中，保留各空档原来的 $P$，把每份记录夹层的 $P$ 换为 $P-\Lambda$。记这个有序算子乘积为 $K$。有
$$
        \boxed{\quad
         |\mathcal R(f,g)-\langle K f,g\rangle|
             \le C_n L^{-2}(r_i/r_j)^2 \|f\|_2\|g\|_2 .
              \quad}                                                        \tag{4}
$$
$C_n$ 无须对记录数一致。

确实，固定各份图样，夹层用 $T(y)$，空档用 $\operatorname{diag}(1,P)$，按顺序相乘为 $T_*$。归一图样密度 $d=\langle T_*1,1\rangle$ 是联合概率除以各单项概率之积。由 (1) 和 $T(y)$ 有界，$d=1+O_n(L^{-2})$，因为把各空档全部换成常数投影后结果为一。所求协方差的平均，是以下行列式除以 $d$ 后，按各单图样的**独立乘积概率**求平均，
$$
       \det\begin{pmatrix}
        \langle T_*1,1\rangle & \langle T_* f,1\rangle\\
        \langle T_*1,g\rangle & \langle T_* f,g\rangle
            \end{pmatrix}.
$$
它也是二次外幂 $\bigwedge^2 T_*$ 在 $1\wedge f,1\wedge g$ 上的矩阵元。在每个空档外幂中，$1\wedge\mathcal H$ 的传递为 $P$，$\bigwedge^2\mathcal H$ 上至多 $\|P\|^2$，两块无交叉。故全行列式至多 $C_n(r_i/r_j)^2\|f\|_2\|g\|_2$，因所有夹层的长度比都只为固定倍数。把 $d$ 换成一即只有 (4) 的误差。若有任一个空档使用第二块，另多出 $C L^{-2}$，总费用也可纳入 (4)。只用第一块时，夹层外幂的相应压缩是 $B(y)-b(y)a(y)^*$。各夹层现在可以独立平均，正好给 $P-\Lambda$，证 (4)。

若 $f,g$ 本来在首层内和末层外，只需先分别投到这两层。因为 $\mathcal A$ 在中间，四种插入 $1,f,g,fg$ 都可用相应的投影。对非中心化读数可先各自减去常数。
