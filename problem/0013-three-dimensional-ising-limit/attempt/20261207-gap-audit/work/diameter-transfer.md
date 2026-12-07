# 按四端直径传递同宽的体窗缺口

在三维零场最近邻临界 Ising 无限自由态，记 \(g(x,y)=\langle\sigma_x\sigma_y\rangle\)，\(u=-U_4\)，\(q(t)=g(0,te_1)\)，\(\chi_W=\sum_{|x|_\infty\le W}g(0,x)\)，\(h_W=\chi_W/W^3\)。将尺度 \(W\) 的固定非零非负光滑紧支体窗归一成概率权 \(P\)，写 \(G=g(P,P)\)，\(d_W=u(P,P,P,P)/G^2\)。固定 \(0<\rho<M\)。对每个充分大的 \(W\) 和所有六个点对都满足 \(\rho W\le|a_i-a_j|_\infty\le MW\) 的指定四元组，有
\[
 \frac{u(a_1,a_2,a_3,a_4)}{h_W^2}
       \ge \exp[-C_{\rho,M,P}(1+d_W^{-1/3})].                         \tag{1}
\]
三个指定配对的原双流接通概率各有同型下界。此前指数上的额外因子 \(\log(4/d_W)\) 来自用同一个最坏磁腿价格走遍全部距离。下面按四端实际直径寻找一次磁腿，使它的对数价格至多正比于它前进的距离。[此前的同宽估计](pointwise-magnetic-transfer.md)

## 从原四阶挑一段距离

窗满足 \(\|P\|_\infty\le C_PW^{-3}\)，支撑直径至多 \(D_PW\)，且 \(G\asymp_P h_W\)。固定倍径上 \(\chi_{CW}\le C'\chi_W\)。以下距离分壳取最大范数。对带标四元组以 \(D\) 记直径，写 \(d(E)=G^{-2}\sum_{\mathbf a\in E}P_{a_1}\cdots P_{a_4}u(\mathbf a)\)。对 \(1\le t\le D_P W\)，有
\[
 \begin{split}
 d(D<t)&\le C_P(t/W)^3 (\chi_{2t}/\chi_W)^2,\\
 d(t\le D<2t)&\le C_P(t/W)^3
           \frac{t^3q(t)}{\chi_W}\frac{\chi_{2t}}{\chi_W}.             \tag{2}
 \end{split}
\]
取整数 \(t\)，非整数截止可取整并调整常数。第一式用 \(u\le2g_{12}g_{34}\)。固定第一站，第三站在半径 \(t\) 内，至多 \(Ct^3\) 种选择；第二、四站的两条磁腿各求和至多 \(\chi_{2t}\)。余三枚窗权各按 \(C_PW^{-3}\) 计。第二式将实现直径的一对排在第一、二槽。其二点依 MMS 单调性至多 \(q(t)\)，第二、三站各有至多 \(Ct^3\) 种位置，第四站的二点求和至多 \(\chi_{2t}\)。计入六种选对，再除以 \(G^2\)，即得所示壳质量。

取小常数 \(\epsilon>0\)，令 \(l=\lfloor\epsilon W d_W^{1/3}\rfloor\)，先设 \(l\ge 64\)。若所有 \(t=2^k l\le D_PW\) 都有 \(A(t)=t^3q(t)/\chi_W<e^{-t/l}\)，则由 (2)
\[
 d_W\le C_P(l/W)^3
        \left[1+\sum_{k\ge0}2^{3k}e^{-2^k}\right]<d_W .
\]
这里用到了 \(\chi_{2t}\le C_P\chi_W\)，并先按固定窗选择 \(\epsilon\)。故至少有一个壳给出
\[
                      l\le t\le D_PW,\qquad A(t)\ge e^{-t/l}.          \tag{3}
\]
自旋全同站的正四阶确保 \(d_W>0\)。

## 利用这一段将磁腿延拓到宏观距离

MMS 给 \(g(a,x)\ge q(t)\) 当 \(|a-x|_1\le t\)。现取半径 \(s\ge t\)，假定 \(g(a,x)\ge H h_W\) 于整个 \(\ell^1\) 球 \(|a-x|_1\le s\)。在 \(s<|a-b|_1\le s+\lfloor t/8\rfloor\) 内，从 \(b\) 沿最短路向 \(a\) 退 \(\lfloor t/3\rfloor\) 步，再取半径 \(\lfloor t/16\rfloor\) 的球 \(S\)。有 \(|S|\ge c t^3\)，它在前一个球内，且各站距 \(b\) 在 \([t/5,t]\) 内。于是
\[
   q(t)\le g(y,b)\le C_P\chi_W/t^3,\qquad
   \sum_{y\in S}g(x,y)\le C_P\chi_W\quad(x\in S).
\]
上界由轴向单调性及 \(\chi_{Ct}\le C_P\chi_W\) 得到。用实际有源根的[两访估计](pointwise-magnetic-transfer.md)式 (3)，以 \(U=\sum_{x\in S}g(a,x)\) 记一次访问磁量，
\[
  g(a,b)\ge
  \frac{(\sum_{x\in S}g(a,x)g(x,b))^2}
       {2\sum_{x,y\in S}g(a,x)g(x,y)g(y,b)}
       \ge c_P\frac{q(t)^2t^3}{\chi_W^2}U
       \ge c_PH h_W A(t)^2 .
\]
故每步保留至少 \(\min(1,c_P A(t)^2)\) 的已有下盖。初值是 \(q(t)/h_W=A(t)(W/t)^3\)。覆盖任意固定 \(C_1 W\) 半径至多需 \(C_{C_1}(1+W/t)\) 步。由 (3)，初值和每步各自的负对数至多 \(C_P(1+t/l)\)，总价格至多 \(C_{C_1,P}(1+W/t)(1+t/l)\le C'_{C_1,P}(1+W/l)\)。得到
\[
 \inf_{|a-x|_1\le C_1W}\frac{g(a,x)}{h_W}
                 \ge \eta=\exp[-C_{C_1,P}(1+d_W^{-1/3})].             \tag{4}
\]

## 三次指定磁端

这一步也可独立用于有更好二点下盖的原宽。若在 (4) 的区域已有任意 \(0<\eta\le1\) 的下盖，且 \(C_1\) 取到足以容纳四元组和窗，则有
\[
         \frac{u(a_1,a_2,a_3,a_4)}{h_W^2}
                       \ge c_{\rho,M,P}\eta^7 d_W^8 .                  \tag{5}
\]
对第一枚标记求平均，可取一站 \(x\in\operatorname{supp}P\) 使 \(u(x,P,P,P)\ge u(P,P,P,P)\)。将 \(x\) 和三个窗一同平移，让 \(x\) 落在预先指定的 \(a_1\)。记平移后的窗为 \(P'\)，它的全部站距 \(a_1\) 至多 \(C_PW\)。现依次指定其余三端。在[移槽式 (3)](four-point-port.md)中，由 \(g(a_i,y)\ge\eta h_W\) 和 \(\sup_y g(P',y)\le C_Ph_W\)，有
\[
      J_p\le C_P\eta^{-1}g(P',p)\le C'_P\eta^{-1}h_W .
\]
对其余任意两个槽，\(g(q,r)\le C_{\rho,P}h_W\)。两槽均为单站时用指定点分离，其余情形用窗磁腿上盖。写 \(v=u/h_W^2\)，每次替换有 \(v_{\rm new}\ge c\eta v_{\rm old}^2\)。从 \(v_{\rm old}\ge c_P d_W\) 出发，三次即得 (5)。在一致二点平台上这将此前的 \(d_W^{16}\) 改成 \(d_W^8\)。将 (4) 代回 (5)，用 \(0<d_W\le2\) 即得 (1)。

若 \(\lfloor\epsilon Wd_W^{1/3}\rfloor<64\)，直接由[逐站守恒式 (2)](four-point-port.md)得到 \(g(a,x)u(x,b,c,d)\le 3u(a,b,c,d)/2\)。从四端同站的 \(u=2\) 开始，以最近邻步移到四个目标点。每步保留至少 \((2/3)\tanh(\beta_c J)\)，共需 \(O_M(1+W)\) 步。此时 \(W\le C_Pd_W^{-1/3}\)，且 \(h_W\) 有绝对上盖，故仍得 (1)。最后，对任意一个指定配对，换源使其接通率等于 \(u/(2g_{ij}g_{kl})\)。分母至多 \(C_\rho h_W^2\)，故三个配对都满足所述下盖。以上换源和访问式可先在耗尽全格的有限自由宿主证明，对每个固定宽度取热力学极限。

## 检验指数上的三分之一次幂

(1) 的证明也适用于正温高温相的齐次最近邻铁磁格，常数可依赖耦合。取 \(0<\tanh(\beta J)<1/5\)。高温展开中从奇边抽一条自避磁路，剩下偶图的权和至多为全部偶图的权和；长度 \(n\) 的自避路数至多 \(6\cdot5^{n-1}\)。所以 \(q(t)\le C e^{-ct}\)，\(1\le\chi_W\le C\)。全同站项给 \(u(P^4)\ge2\sum_xP_x^4\ge c_PW^{-9}\)。反之从 \(t=1\) 起将 (2) 按二幂求和，得
\[
           c_PW^{-3}\le d_W\le C_PW^{-3}
              \left[1+\sum_{k\ge0}2^{6k}e^{-c2^k}\right].
\]
对宏观分离的四端，\(u\le2g_{12}g_{34}\le C e^{-c_\rho W}\)，而上述逐站移动给 \(u\ge e^{-C_M(1+W)}\)。因 \(h_W\asymp W^{-3}\)，该模型满足
\[
          -\log[u(a_1,a_2,a_3,a_4)/h_W^2]\asymp W\asymp d_W^{-1/3}.
\]
因此若要在三维临界点进一步改进 (1) 的幂，需要使用能区分临界和高温磁关联的输入。精确临界点上 \(\limsup_W d_W>0\) 仍待证明。
