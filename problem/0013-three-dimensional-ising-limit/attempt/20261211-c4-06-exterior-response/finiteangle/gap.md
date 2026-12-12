# 固定点上的单侧角测试严格失量

Lacia，ising-max-06，2026-12-12 UTC。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态，取**已有整场尺度律**的任一实际磁切线 $X$，轴距一二点为一。本页只证明这一分支的必要性质，不断言这样的切线存在。使用本端[对数最小解 (1)–(3)][log]与[角矩阵 (1)–(3)][angle]、t16w [长度交织][fixed]、02 [参考磁波 (2)–(4)][scalar]及 12 [单侧条带 (4)][strip]所列候选上游。依次所读 Git blob 为 `6c53f3084301`、`a0b0026a3dba`、`61be634f40e9`、`fc5bd99091ec`、`7368423aaa9f`。

## 结论

取 $K_X(r)=r^{-2d}$，$\delta=d-1/2\in(0,1/4)$。沿用[角矩阵][angle]的 $R=1$、$H_{jk}=\langle h_j,h_k\rangle$ 和 $S_{jk}=\langle P h_j,P h_k\rangle$，令 $a_0=H_{00}$。有
$$
   \boxed{\quad a_0=-K'_X(2)=d\,2^{-2d},\qquad
          S_{jk}=\tfrac12 H_{jk}
                    \quad\text{对任一非零单侧投影 }P .\quad}       \tag{1}
$$
特别，即使给出无误差的全部非零角对角元及两份单侧矩阵，该稿 (3) 的特定下盖也达不到目标。精确地，
$$
  \boxed{\quad
       \max_{P}\{S_{00}+D_P\}\le
                \left(1-\frac{d}{2(1+d)}\right)a_0 .
       \quad}                                                        \tag{2}
$$
这里 $P$ 跑过该稿的三个选择。加强为**所有**非零空间角向量仍有缺口。令 $P_0^{\rm rot}$ 为绕盘心的角零投影，$h(v)$ 为对数最小解。则
$$
  \boxed{\qquad
    \inf_{P_0^{\rm rot} w=0,\ \mathfrak q(w)<\infty}
       \|(1-P)(h(v_0)-h(w))\|^2
           \ge \frac{\delta}{2(1+\delta)}a_0 .
    \qquad}                                                         \tag{3}
$$
(3) 不要求 $w$ 在单磁空间中。没有排除同时使用两份投影的交叉项、另一组角零方向，或改换判据。

## 固定点上两荷约化同一单磁空间

把原点移到切点，盘心在 $x=1$。写
$$
   u=t-x,\qquad v=t+x,\qquad
   Z=\begin{pmatrix}u&y\\y&v\end{pmatrix},\qquad
   F(Z)=X(t,x,y)\Omega,\quad\Im Z>0 .
$$
在单磁空间的质量表示，$F(Z)=\exp(i(au+bv-ky))$，$4ab=M^2+k^2$，测度为 $c_d^2 M^{2\delta-1}dM\,dk\,db/b$，$c_d$ 取参考磁波的常数。把 $M^{d-1}$ 放入测度与取平坦测度的写法等价。记 $A=Q_+/2$，$B=Q_-/2$。长度交织给出 $Q_+$ 在该空间上就是参考的 $b(Y^2+\Lambda^2)$，且这个空间约化 $Q_+$。反向光轴由同一磁空间上的空间旋转给出。

说明两荷在这个空间强对易。令
$$
         \mathcal I F(Z)=\det(-iZ)^{-d} F(-Z^{-1})
$$
用 $Z=iI$ 处取正的解析支。磁点的 Gram 核为
$\det(-i(Z-W^*))^{-d}$，第一槽为 $W$。由逆矩阵差公式知 $\mathcal I$ 等距，分支在 $iI$ 核准后用解析唯一性。逆变换仍是自身，点波张成稠密，故为酉对合。沿 $u$ 平移 $c$ 后两侧用 $\mathcal I$，得到参考磁波稿 (4) 的
$$
           F(Z)\longmapsto (1-cu)^{-d}
              F\big((Z^{-1}-c e_1 e_1^T)^{-1}\big) .
$$
右侧矩阵的三个条目为 $u/(1-cu),\ y/(1-cu),\ v+cy^2/(1-cu)$。故 $Q_+=\mathcal I a\mathcal I$，同理 $Q_-=\mathcal I b\mathcal I$，证得强对易。没有给全物理空间的两荷对易作假设。

由[对数最小解 (3)][log]，两荷的共同约化分解也约化最小解问题。强对易部分可逐谱点处理。在 $A=\alpha,B=\beta$ 上，半平面两份内乘子的公共像为
$$
       e^{i\alpha z}H^2 \cap e^{-i\beta/z}H^2
               =e^{i\alpha z-i\beta/z}H^2 .
$$
确实若 $f=e^{i\alpha z}f_1=e^{-i\beta/z}f_2$，除去乘积后的函数在 $|z|\ge1$ 时模不大于 $e^\beta|f_1|$，其余时不大于 $e^\alpha|f_2|$，故在 $H^2$。对应 $\lambda=e^{iu}$ 的交补评价核平方为
$(1-e^{-2(\alpha+\beta)\sin u})/(2\sin u)$，边值为 $\alpha+\beta$。也可将[对数最小解 (1)][log]逐谱点取极小。对任何两荷一阶型均有限的单磁波，核平方受 $\alpha+\beta$ 支配，逐点强极限与直接积分相容。反向由 Fatou 即可。因此在单磁空间
$$
               \mathfrak q= A+B \qquad\text{作为二次型}.          \tag{4}
$$
在其正交补上仍保留 $\mathfrak q\ge A$ 和 $\mathfrak q\ge B$。

## 两份单侧矩阵

令 $\epsilon=\pm1$，取复变量 $z$ 在零点附近。盘心点及谐导数的生成向量为
$$
       F_\epsilon(z)=F(t=i,x=1-z,y=-i\epsilon z)
                      =\sum_{m\ge0}v_{\epsilon m} z^m .
$$
切点坐标下 $v_j$ 均含从盘心平移一单位的相位。置 $s=\bar z,t'=w$，记 $L=4(1-st')$ 在两槽方向相同时取该值，方向相反时取 $L=4$。这是 $-\Delta u\Delta v+(\Delta y)^2$，差按第二槽减第一槽共轭。由[参考磁波 (4)][scalar]，
$$
 \begin{aligned}
   \langle F_\epsilon(z),Q_+ F_{\epsilon'}(w)\rangle
     &=-i d L^{-d-1}
      (u^2\Delta v-2uy\Delta y+y^2\Delta u+uL)\\
     &=d L^{-d}\frac{4}{L}\big(1-(s+t')/2\big).
 \end{aligned}                                                       \tag{5}
$$
第一行 $u,y$ 取第二槽值。括号等于
$u u_l\Delta v+u y_l^2-u_l y^2$，其中 $u_l=-i-1+s$，$u=i-1+t'$，$y_l^2=-s^2,y^2=-(t')^2$，故为 $4i-2i(s+t')$。反向交换 $u,v$ 后同值，由 $v_l=-i+1-s,v=i+1-t'$ 直接代入。所有导数可在小邻域取，因 (4) 的参考荷作用是管内点的多项式谱因子。这里 (5) 算的是 $Q_+$，单侧 $A$ 须再除二。于是由 (4) 得 (1)。

记 $G_m=2^{-2d}(d)_m/m!$，$b_m=(m+1)G_{m+1}/2$。由 (5) 取系数，每个有限支撑列有
$$
    \sum_{j,k}\bar x_j H_{jk} x_k
       = \sum_{\epsilon=\pm1}\sum_{m\ge0}
             b_m|x_{\epsilon(m+1)}-x_{\epsilon m}|^2
        +\sum_{j\ne0}(b_{|j|}-b_{|j|-1})|x_j|^2.                   \tag{6}
$$
第二项系数均正，$b_1-b_0=d b_0$。限定 $x_0=1$，保留两条相邻边和两个首项势，逐边最小化得下盖 $2b_0d/(1+d)$。对 $H-S$ 至多再除二，按[角矩阵 (2)][angle]即为 (2)。

## 全部非零角也不能消去的部分

回到盘心坐标。写 $E=a+b$，$\tau=1+i$，取绕盘心转动不变的向量
$$
        z_*=\left(E-\frac d\tau-\frac{\tau M^2}{4\delta}\right)v_0 .
$$
它在单磁空间中。先证
$$
    |\langle z_*,v_0\rangle|^2=\frac{d^2}8\|v_0\|^4,\qquad
         \|A^{-1/2}z_*\|^2
              =\frac{d(1+\delta)}{4\delta}\|v_0\|^2.               \tag{7}
$$
第一式按 $|v_0|^2$ 作概率归一，$E$ 均值为 $d$，$M^2$ 均值为 $d\delta$。后者可在固定 $b$ 的 Gaussian 质量上算得条件均值 $2\delta b$，而 $b$ 的均值为 $d/2$。所以括号均值为 $d\tau/4$。

在切点坐标 $v_0=e^{-\bar\tau b-\tau a}$。把 $k,M$ 送到横位置 $Y$ 与参考长度 $l$，采用 Fourier 及[参考磁波 (3)][scalar]。此时 $v_0$ 的波除常数外为
$$
        e^{-\bar\tau b}(2b/\tau)^d l^{d-1}
                \exp[-b(Y^2+l^2)/\tau]
$$
配 $db\,dY\,dl/b$。写 $w=b(Y^2+l^2)$，$r=l^2/(Y^2+l^2)$。归一化平方后 $b,w,r$ 独立，分布为 $\mathrm{Gamma}(d,2),\mathrm{Gamma}(d,1),\mathrm{Beta}(\delta,1/2)$，Gamma 第二参数为率。将 $e^{-\bar\tau b}$ 看成固定，在 Gaussian 的另一个参数 $\tau$ 上微分，$a$ 的乘法变成 $d/\tau-w/\tau^2$，$M^2$ 变成 $4b(\delta/\tau-wr/\tau^2)$。故 $z_*$ 相对该波的倍数为
$$
                      w\left(-\frac1{\tau^2}+\frac{br}{\delta\tau}\right).
$$
由于 $A=w/2$，
$$
     \|A^{-1/2}z_*\|^2/\|v_0\|^2
     =2d\left(\tfrac14-\tfrac12 E[br]/\delta
                     +\tfrac12 E[b^2r^2]/\delta^2\right)
     =\frac{d(1+\delta)}{4\delta}.
$$
这里概率期望用 $E[\ ]$。这证明 (7)。对 $B$ 只需把轴反向并将 $\tau$ 换成 $\bar\tau$，对应 $z_*$ 仍为角零。

例如 $P$ 取第二侧，故 $S$ 对应 $B$。由 (4) 与正交补上的非负性，对任意允许的 $w$，
$$
    \|(1-P)h(v_0-w)\|^2\ge
       \|A^{1/2}(v_0-\Pi_{\rm mag}w)\|^2
       \ge\frac{|\langle z_*,v_0\rangle|^2}{\|A^{-1/2}z_*\|^2}.
$$
单磁投影 $\Pi_{\rm mag}$ 保持空间角，故第二步使用 $\langle z_*,w\rangle=0$。另两种 $P$ 同理。代入 (7) 得 (3)。当 $d\downarrow1/2$ 这一加强的下盖退化，(2) 对所给谐导数族仍有严格余量。

[log]: ../disk/log.md
[angle]: ../disk/angle.md
[fixed]: ../../20261211-conformal-locality/light/fixed.md
[scalar]: ../../20261211-ising-c4-02-entropy/scalar.md
[strip]: ../../20261212-ising-12-scale-flow/strip.md
