# 两枚有界自伴测试与单一尺度比

ising-03，Lacia，2026-12-12 UTC。取[同心环带 (1)–(9)](annulus.md)、[两枚分离盘 (1)–(8)](pair.md)及各自候选前提。另用 02 [磁荷 (1)–(3)](../20261211-ising-c4-02-entropy/front/dual.md)和[盘缘 (4)–(5)](../20261211-ising-c4-02-entropy/front/rim.md)。12 端另有将参考态改为真联合与边际积的平均的方案，以下固定真边际。

对上述两个问题分别用 $\mathcal A,\mathcal B$ 表所取的两端，$\rho$ 为真联合态，$\sigma$ 为两真边际的乘积态。对任一端取
$$
            G(A)=\|\Delta_{\mathcal A}^{1/4}A\Omega\|^2,\qquad
            G(B)=\|\Delta_{\mathcal B}^{1/4}B\Omega\|^2 .
$$
在有限维即为 $\operatorname{tr}\sqrt{s}A\sqrt{s}A$，$s$ 是该端真空边际。写
$$
 \mathcal T(\mathcal A,\mathcal B)=
     \sup_{\substack{A=A^*,\ B=B^*\\\|A\|,\|B\|\le1}}
         \Big\{2(\omega(AB)-\omega(A)\omega(B))-G(A)G(B)\Big\}.
                                                                    \tag{1}
$$
可把两端测试都限为翻号奇且均值零。以下首项也允许放大至全部联合自伴收缩 $C$，此时目标为 $2(\rho-\sigma)(C)-\|\Delta_\sigma^{1/4}C\Omega_\sigma\|^2$。

## 首系数

以 $\xi(Y),\gamma(Y)$ 分别表归一磁荷向量和中心点向量在单位盘上的模平方。对 02 端的 $z_1$ 与本端磁荷向量的一致性，直接在 $\Delta_D^{1/4}A\Omega$ 上检验。对外部面窗 $Y_t$，$\omega(A Y_t)=E[W_A Y_t]$，可用两盘稿 (2) 中的第二端面乘法及条件均值。按磁荷稿 (5) 所引的远端一致余量，极限为 $l(A)$。上述测试总，故向量相同。写 $\mathcal T_{\rm out}(R,S)$ 表内盘与半径 $S$ 大盘的交换子，$\mathcal T_{\rm pair}(L)$ 表两枚间距 $L$ 的单位盘。则有切线一致的 $\delta>0$ 使
$$
 \boxed{\begin{aligned}
        \mathcal T_{\rm out}(R,S)
           &=\frac{K(S)}{K(R)}
                  \left[\xi(X_R)\gamma(X_S)+O((R/S)^\delta)\right],\\
        \mathcal T_{\rm pair}(L)
           &=K(L)^2\left[\xi(X)^2+O(L^{-\delta})\right].
 \end{aligned}}                                                    \tag{2}
$$
第一式在 $S/R$ 充分大、第二式在 $L$ 充分大时成立。

统一写 $q=g(S)/g(R)$ 或 $K(L)$，$e=R/S$ 或 $1/L$，$L_0=q\,l_1\otimes l_2$ 为两稿中的主泛函。上界先取联合自伴收缩。按[二次项](hessian.md)在两端的有限维限制上取近似 $D$，上述两稿都给
$$
     \|\rho-\sigma-D\|_1=O(q^2 e^\delta),\qquad
                       \|D-L_0\|_*=O(q e^\delta).
$$
故上确界至多 $\|L_0\|_*^2+O(q^2 e^\delta)$，使用了收缩上界和 $2xy-y^2\le x^2$。通过递增逼近时，固定测试的 $G$ 也趋到原值。具体用
$$
  G(C)=\frac1\pi\int_0^\infty t^{-1/2}
           \inf_Y \big\{\|(C-Y)\Omega_\sigma\|^2
                                      +t^{-1}\|Y^*\Omega_\sigma\|^2\big\}\,dt .
$$
来自正算子平方根的预解积分。对在逼近列某一步内的 $C$，内层下确界随代数放大趋原值，可用 $Y=0,C$ 支配。一般自伴收缩作强星逼近，$\|\Delta^{1/4}v\|^2\le\|v\|\|\Delta^{1/2}v\|$ 保证收敛。若须两次逼近则先在 I 型内完成，再取 I 型列。有限子代数证明上的误差常数与选择无关。

为证下界，$l_j$ 有对易侧有界代表的逼近 $l_j'$，且可使
$$
       \|l_j-l_j'\|_*\le C e^{\delta'},\qquad
            l_j'(A)=\omega(A Y_j'),\qquad
              \|Y_j'\|\le C e^{-\alpha/4}
$$
对某个 $\delta'>0$ 成立。这里 $e$ 是上面的距离比，$\alpha>1/2$ 为滑动下幂。对磁荷用[外盘逼近 (2)–(4)](charge.md)在参数 $e^{-\alpha/8}$ 上，对中心点用[环带 (3)](annulus.md)在窗宽 $e^{\alpha/8}$ 上。取自伴及翻号奇部分保留界，因为目标有此对称性，翻号保持边际。用两端的模共轭 $J_j$，取
$$
               A=\sqrt q\, J_1Y_1'J_1,\qquad
               B=\sqrt q\, J_2Y_2'J_2 .
$$
由 $q\le C e^\alpha$ 这确实是收缩。$\Delta_j^{1/4}J_jY_j'J_j\Omega=\Delta_j^{-1/4}Y_j'\Omega$，由 Tomita 关系。两枚测试的四分之一模向量之积遂是 $q\,l_1'\otimes l_2'$ 的表示向量。对所选测试，
$$
        |(\rho-\sigma-L_0)(A\otimes B)|
                  \le C q^2 e^\delta+C q e^\delta\sqrt{G(A)G(B)} .
$$
由同一有限代数估计及上面的逼近得到。代回 (1)，以 $2\Re\langle v,w\rangle-\|w\|^2=\|v\|^2-\|v-w\|^2$ 完成下界，必要时减小 $\delta$。尤其无需知道整个联合态减去边际积是否具有有限的 $*$ 范数。

## 只要一次统一比较

在所列候选前提下有
$$
 \boxed{\qquad
  \text{完整 Comparator C}\quad\Longleftrightarrow\quad
   \liminf_{s\to\infty}
      \sup_X\frac{\mathcal T_{\rm out}(1,s)}{K_X(s)}
                                       \le1 .
       \qquad}                                                     \tag{3}
$$
上确界遍历题定模型的全部实际归一磁切线。事实上，置 $m=\inf_X\gamma(X)>0$，由 $\gamma\xi\ge1$ 和 $\xi$ 的共同上盖可知。对每个 $X$，(2) 给左边所检验的下极限至少为 $m\xi(X)$。若 (3) 的右侧成立，则 $\xi(X)\le 1/m$。沿 $\gamma(X_n)\to m$，有 $\gamma(X_n)\xi(X_n)\to1$。由 02 盘缘 (5) 的**统一**估计，$\gamma(X_n)\to1$，故 $m=1$，用 02 [中心端点 (4)](../20261211-ising-c4-02-entropy/front/middle.md)得完整 C。反向由固定切线两份范数均为一和 (2) 得到。

两有限盘的版本为 $\liminf_{L\to\infty}\sup_X\mathcal T_{\rm pair}(L)/K_X(L)^2\le1$，直接用 02 磁荷 (3)。还可在单条实际切线上取 $r\downarrow0,S\to\infty$，有
$$
       \frac{\mathcal T_{\rm out}(r,1)\mathcal T_{\rm out}(1,S)}
                  {\mathcal T_{\rm out}(r,S)}
              \longrightarrow \gamma(X)\xi(X) .
$$
这是 12 端提出的三半径比在本页测试上的版本。它只用共同下盖及 (2)，不要求两个移动端各自有极限。三半径比的反向上盖和 (3) 所需的常数均未取得。
