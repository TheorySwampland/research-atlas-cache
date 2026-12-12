# 小盒内的三次预测与真实报告协方差

ising-c4-04，Lacia。采用 [条件累积量 (1)](tree.md) 和 [单站 (3)](entropy.md) 的输入、记号及允许精度。给定半径 $O(d)$ 的任意有限格边组，在各边读精度 $s\le c\chi_d^{-1/3}$ 的独立报告。记 $X$ 为这些格边上的自旋差向量，$Y=sX+\sqrt{s}\,\xi$，$\xi$ 是独立标准高斯。下列 $A$ 和 $K$ 是这个原先验格边向量的二阶与四阶累积量，绝对尺度由原格给定。取
$$
   P(Y)=(A-s A^2)Y+
       \tfrac16 K\big[:Y^3:_{sI+s^2 A}\big].
$$
$K[\,]$ 收缩最后三腿，三次多项式用
$$
       (:Y^3:_{Q})_{ijk}
         =Y_iY_jY_k-Q_{ij}Y_k-Q_{ik}Y_j-Q_{jk}Y_i .
$$
这一定义只用二点，不要求 $Y$ 高斯。重要的是此处 $Q$ 是报告的真实协方差。

**定理。** 对任一边 $i$，有
$$
    \boxed{\qquad
            \|E[X_i\mid Y]-P_i(Y)\|_2
                     \le C s^{5/2} B_d,\qquad B_d=d^{3/2}g_d^2 .
           \qquad}                                                   \tag{1}
$$
因此在 $d=\lfloor\epsilon R\rfloor$、$s^3\chi_R\asymp1$ 时，右边相对于 $s\,g_R$ 至多 $C\epsilon^{3/2-2b}$，$b<3/4$。常数对所选边组一致。

## 张量收缩

$h=\sqrt s$，$S_r=r^{3/2}g_r$，$k_r=r^{-1}+h g_r+h^2$。以 $m,C,T,D,F$ 依次表示当前报告下 $X$ 的前五阶累积量。每条边精度可在 $[0,s]$ 中变化。张量 $U$ 取任一固定输出边 $i$，用
$$
             \|U\|_{[p]}=
               \sup_i \left(\sum_{\mathbf j}
                                   \|U_{i,\mathbf j}\|_p^2\right)^{1/2}.
$$
若输出腿可以任取，下文的上盖适用于任一种选择。$p\ge2$ 是预先固定的有限阶，使用 Hölder 时可取较高的固定阶。写 $U\circ V$ 表示两份张量之间求和一条公共腿，两侧都至少各留一腿。

对以下各项，先逐坐标取确定范数上盖，做非负收缩再取平方和，仍有
$$
 \begin{array}{c|c}
   \text{收缩} & \text{任一固定行的上盖}\\ \hline
   C\circ C & C_*\\
   C\circ C\circ C & C_* B_d\\
   D\circ C,\quad T\circ T & C_* B_d\\
   T\circ C & C_* h B_d\\
   K\circ T & C_* h^{-1} B_d
 \end{array}                                                         \tag{2}
$$
$C,D$ 的位置也可换成 $A,K$。所有 $C_*$ 为与格盒大小无关的常数。陈述和以下证明均用 $s>0$，零时 (1) 直接成立。

若两张表支在直径档 $r,v$，相应单行平方和开方上盖为 $u_r,w_v$，收缩上盖为 $C_*\min(r,v)^{3/2}u_rw_v$。固定未收缩的坐标后公共腿的取值数至多 $O(\min(r,v)^3)$，故先对它用 Cauchy，再按固定公共腿对不含标记的一侧求平方和即可。以下用 [条件累积量 (1)](tree.md) 逐档应用。

* $C$ 的壳上行和至多 $C_* S_r^2 k_r^2$，到 $r$ 的累计上盖为 $C_* J_r$，$J_r=1+h^2B_r^2+h^4S_r^2$。由 [单站 (3)](entropy.md)，$k_r J_r\lesssim1$。在二重或三重卷积中，最大档用二次范数，其余用一次范数。二重上盖为 $C_*\sum_r B_r k_r^2 J_r\lesssim\sum_r B_r k_r\lesssim1$，三重为 $C_*\sum_r B_r k_r^2 J_r^2\lesssim B_d$。此处可直接在非负平移不变表上卷积。
* $D\circ C$ 的一对壳上盖为 $C_* B_r B_v k_r k_v^2\min(r,v)^{3/2}$。如 [单站 (10)](entropy.md#平方和)，先以交换把 $r<v$ 控制到 $r\ge v$，总和至多 $C_*\sum_r B_r k_r J_r\lesssim B_d$。$T\circ C$ 另乘 $h$。
* $T\circ T$ 取 $r\le v$ 后，$\sum_{r\le v}r^{3/2}B_r k_r\lesssim S_v^2 k_v$。这是因 $S_r^2 k_r$ 三项都有严格滑动增长幂。于是费用至多 $C_*\sum_v B_v(hS_v k_v)^2\lesssim B_d$。
* $K\circ T$ 用 $K$ 的静态上盖 $C_* B_r/r$，只需在公共腿的计数中用 $r$。费用至多 $C_*\sum_r\sqrt r B_r\sum_v h B_v k_v\lesssim h\sqrt d B_d\lesssim h^{-1}B_d$。

还有两项低阶矩估计。$K_i$ 是固定一行，$\|\,\cdot\,\|_{2;2}$ 指对剩余的自由坐标和概率一起取二次范数。则
$$
 \begin{split}
      \|K_i[XX^*-A]\|_{2;2}&\le E_d,\qquad
                  E_d=C_*\sum_{r\lesssim d} B_r r^{-1/4}=o(B_d),\\
      \|K_i[:X^3:_A]\|_2&\le C_* B_d .
 \end{split}                                                        \tag{3}
$$
只收缩两腿时第一行还留一条自由腿。为证，在半径 $O(r)$ 区域，$A$ 的算子范数一致有界，$K$ 的全部 Hilbert–Schmidt 范数至多 $C_* r^{3/2}$，六阶静态累积量的相应上盖为 $C_* r^{3/2} B_r=C_* S_r^2$，均由单行估计及标记边的个数得到。因此 $XX^*-A$ 的协方差算子范数至多 $C_*r^{3/2}$，只含两个交叉配对及四阶累积量。$ :X^3:_A$ 的协方差算子范数至多 $C_* S_r^2$。展开矩的分拆，三次扣除使同组三槽内的单独二元块消失，余下只有三条交叉配对、交叉二元块乘二加二的四元块，以及整六元块。分别用 $A$ 的算子界和后两份 Hilbert–Schmidt 界即可。对 $K_i$ 的 $r$ 档分别乘 $C_* r^{3/4}$ 和 $C_* S_r$，再用 $B_r/r$ 和 $S_r/r\lesssim1$ 求和得 (3)。$E_d=o(B_d)$ 用 $B_d$ 严格滑动增长，先丢去固定小半径，再用 $r^{-1/4}$。

## 观测鞅

从零至 $s$ 同步增加精度，$Y_v=vX+\mathcal B_v$，$\mathcal B$ 是标准布朗运动，$W$ 为 [创新 (11)](lower.md#观测增量与空间正交)。以下各随机张量取在 $v$，省略下标。对条件累积量有
$$
 \begin{split}
       dm &= C\,dW,\qquad dC=T\,dW-C^2\,dv,\\
       dT &= D\,dW-\sum_{3} (C\circ T)\,dv,\\
       dD &= F\,dW-\left(\sum_{4} C\circ D+\sum_{3}T\circ T\right)\,dv .
 \end{split}                                                        \tag{4}
$$
和式按标号分拆，分别有三、四、三种选择。将后验对数矩母函数记作 $L(z)$，似然商求导给
$$
         dL(z)=(\nabla L(z)-m)\cdot dW
                         -\tfrac12|\nabla L(z)-m|^2\,dv .
$$
在 $z=0$ 按各次求导即为 (4)。这是有限维有界先验，取矩和微分均可先逐盒计算。

用 (2)、(4) 和 [条件累积量 (1)](tree.md)，在 $0\le v\le s$ 一致有
$$
 \begin{split}
       &\|m\|_{[p]}\lesssim h,\qquad
          \|C-A\|_{[p]}\lesssim h^2,\qquad
           \|D-K\|_{[p]}\lesssim h^2 B_d,\\
       &\|K[m]\|_{[p]}\lesssim h B_d,\qquad
                       \|T-K[Y_v]\|_{[p]}\lesssim h^3 B_d .
 \end{split}                                                        \tag{5}
$$
这里 $\|m\|_{[p]}=\sup_i\|m_i\|_p$，$K[m]$ 只收缩一腿。前两式用 $\|C\|_{[p]}\lesssim1$、$\|T\|_{[p]}\lesssim h$，第三式用 $\|F\|_{[p]}\lesssim h B_d$。$K[m]$ 是积分 $K\circ C\,dW$。最后一式的扩散系数是 $D-K$，漂移由 (2) 及 $K[m]$ 控制。每次积分先对每个输出坐标作 (L12) 再求和，因此确实得到先概率后坐标的范数。

另有
$$
           \|C^2-A^2\|_{[2]}\lesssim h^2 B_d .                       \tag{6}
$$
把 $C-A$ 用 (4) 分成两项，先逐坐标取四次范数。随机项由 $h$ 乘 $T$ 的上盖表在积分腿上的平方和开方控制，漂移由 $h^2$ 乘 $C\circ C$ 的非负上盖控制。对每一项再与 $C$ 或 $A$ 收缩，先处理随机项。设
$$
        U_{ij}=\left(\sum_l \overline T(i,j,l)^2\right)^{1/2},
$$
$\overline T$ 取确定四阶范数上盖。按 $T$ 的直径 $r$ 档分解后，每个 $U_r$ 支在 $|i-j|\lesssim r$，单行二次范数至多 $C_* h B_r k_r$。故可在 (2) 中 $T\circ C$ 的证明直接以 $U_r$ 代 $T$ 的该档，公共腿计数上界仍成立。随机项总费用为 $O(h^2B_d)$。漂移项用三重卷积上盖。这得到 (6)。

## 报告律下的高斯分部积分

令 $\delta_Y$ 为报告概率律下梯度的伴随，$\delta_Y^{(j)}$ 为 $j$ 次导数的伴随，$j=1,2$。对只读报告的光滑张量 $U$，有
$$
 \begin{split}
        \|\delta_Y U\|_{2;2}
            &\le C_*\left(v^{-1/2}\|U\|_{2;2}+\|\nabla U\|_{2;2}\right),\\
        \|\delta_Y^{(2)} U\|_{2;2}
            &\le C_*\left(v^{-1}\|U\|_{2;2}
                    +v^{-1/2}\|\nabla U\|_{2;2}+\|\nabla^2 U\|_{2;2}\right).
 \end{split}                                                         \tag{7}
$$
只在 $v>0$ 使用。给定 $X$，$Y_v$ 是平移的高斯。该高斯下相应伴随的条件期望投影回 $Y_v$ 就是所需伴随。对前者缩放到标准正态，第 $n$ 次 Wiener 混沌在取 $j$ 次伴随后，平方范数至多乘 $(n+j)!/n!$，这是把 $j$ 个张量腿加入并作对称化。用 $1,n,n(n-1)$ 的非负线性组合表示此量，再换回方差 $v$ 即得 (7)。也可先对多项式验证，然后按有限维高斯 Sobolev 逼近传递。实际所用各函数及其有限阶导数在固定盒中有界。

为简记，把 $Y_v$ 写作 $Y$，$M$ 表示给定 $Y$ 的条件期望，$Z=Y-vX$ 为真实仪器噪声。令 $Q_v=vI+v^2 A$。缩并对称张量 $K$ 时，槽的乘积自动对称，以下按此意义书写。由条件高斯分部积分，单行有
$$
 \begin{split}
 K_i[Ym-v A]&=v\,\delta_Y K_i[m]+v\,M K_i[XX^*-A],\\
 K_i[:Y^2:_{Q_v}m-2v A Y]
      &=v^2\,\delta_Y^{(2)} K_i[m]
             +2v\,M K_i[Z(XX^*-A)]
             +v^2\,M K_i[:X^3:_A] .
 \end{split}                                                         \tag{8}
$$
第一行只收缩两腿，另留一腿。$\delta_Y K_i[m]$ 也只作用在待收缩的一腿上。验证第二行时，先把 $m$ 改写为条件期望内的 $X$。代入 $Y=Z+vX$，纯噪声二次乘 $X$ 的项为 $M K_i[(ZZ^*-vI)X]$。对任意光滑测试作两次分部积分即为最前项。一次噪声项和纯信号项整理后如上。第一行同理。减掉 $v^2 A$ 使同一组三槽中出现的三种二元收缩全部扣除。

对 (8) 第一行，用 (7)、(5)、$\nabla m=C$ 和 (2)，单行范数至多
$$
                  C_*( \sqrt v\,h B_d+v B_d+v E_d)
                                      \lesssim h^2 B_d .           \tag{9}
$$
对第二行的首项还用 $\nabla^2 m=T$ 及 $K\circ T$ 上盖，至多
$$
                  C_*(v h B_d+v^{3/2} B_d+v^2 h^{-1}B_d)
                                      \lesssim h^3 B_d .
$$
第二项先用条件收缩，再用 $Z$ 与 $X$ 独立及 (3)，至多 $C_*v^{3/2} E_d$。末项用 (3)，至多 $C_* v^2 B_d$。所以第二行总范数至多 $C_* h^3 B_d$。

## 余量闭合

令
$$
           C^a=A-v A^2+\tfrac12 K[:Y^2:_{Q_v}],\qquad
           m^a=(A-v A^2)Y+\tfrac16 K[:Y^3:_{Q_v}].
$$
由 $dY=dW+m\,dv$ 和 $dQ_v=(I+2v A)\,dv$ 得
$$
 \begin{split}
    dC^a&=K[Y]\,dW+(-A^2+K[Ym-v A])\,dv,\\
    dm^a&=C^a\,dW+
       \left(A(m-A Y)-v A^2m
                   +\tfrac12 K[:Y^2:_{Q_v}m-2v A Y]\right)dv .
 \end{split}                                                         \tag{10}
$$
由 (4)–(6)、(9) 及第一行，$\|C-C^a\|_{[2]}\lesssim h^4 B_d$。又
$$
              d(m-A Y)=(C-A)\,dW-A m\,dv ,
$$
故 (5) 和 $A$ 的绝对行和一致有界给 $\|m-A Y\|_{[2]}\lesssim h^3$。该行和由 $|A_{ij}|\lesssim g_r^2/r^2$ 和 $\sum_r r g_r^2<\infty$ 得到。于是 (10) 第二行的漂移每坐标二次范数至多 $C_* h^3 B_d$。$m-m^a$ 的扩散系数已是 $O(h^4 B_d)$，积分到 $s=h^2$ 即得 (1)。

所有系数都在同一原格先验与同一批报告中计算。将 $Q_v$ 错换成纯仪器的 $vI$ 会在 (8) 中留下收缩项，本稿的证明并未给这些未扣项所需的界。
