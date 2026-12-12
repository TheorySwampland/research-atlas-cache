# 任意切线上的迹谱窗和长度正核

沿用[长度截断稿](front.md)中所引的单切线候选结论。这里**撤去** $\mathcal B_X<\infty$，也不使用位置无原子。$Z$ 仅在正长度以上作为局部向量，$Z_q=Z-v_q$，$D$ 表单份剪切谱，$\rho_{0,X}$ 是 $J_\ell$ 的逆质量迹谱。给 $l>0$，写
$$
 \begin{aligned}
      H_f(M)&=\int_0^l f(s)\cos(Ms)\,ds,\qquad
                      f\in C_c^\infty(0,l)\text{ 实},\quad\int_0^l f=1,\\
      a_X(l)&=\frac14\inf_f\int_0^\infty |H_f(M)|^2d\rho_{0,X}(M),
         \qquad F_X(t)=\int_0^\infty 2l e^{-tl}a_X(l)\,dl .
 \end{aligned}
$$
定义 $\mathcal G_X$ 同 06 [奇部单调式 (1)](../../../20261211-c4-06-exterior-response/pencil/monotonicity.md)，$Q_X(p,r)=\langle Z_p,\nu(-r)Z\rangle$ 同 02 [双动量稿 (1)](../../../20261211-ising-c4-02-entropy/infinite/kernel.md)。对 $p,r>0$ 有
$$
 \boxed{\begin{aligned}
     &F_X(p+r)-\frac{2(p-r)^2}{r^2(p+r)^2}Q_X(p,r)
                                     \quad\text{为正半定核},\\
     &0\le\mathcal G_X(p)\le 2F_X(2p),\\
     &F_X(t)\le \frac18\int_0^\infty
           \frac{\log(1+4M^2/t^2)}{M^2}\,d\rho_{0,X}(M)
                        \le C/t .
 \end{aligned}}                                                     \tag{1}
$$
最后的显式核用归一常窗。第一行和第二行可同时使用逐长度的最优窗。若 $Z$ 在正长度上非零，则第二行右侧至多在离散的正参数集上取等。对允许总量无穷的回归测度，见[整轨道稿](orbit.md)。

## 最优窗

令 $P_l=\mathbf1_{\Lambda\le l}$。在 $J_\ell$ 的闭像内，以 $\zeta_l$ 表上述 $-J_\ell H_f/2$ 的闭仿射包中最接近零的向量，故 $\|\zeta_l\|^2=a_X(l)$。由 02 [零动量接触 (1)](../../../20261211-ising-c4-02-entropy/balance/zero.md#质量波及边界项)有
$$
       (I-P_l)\zeta_l=(I-P_l)Z=(I-P_l)J_t[\sin(Ml)/(Ml)] .
                                                                    \tag{2}
$$
这只取固定长度以外的相等。选择窗和 $\zeta_l$ 可测。确实可在单位长度测试空间取可数稠密族，用 $f(s)\mapsto l^{-1}f(s/l)$ 送至任意长度，再依次选平方范数离下确界不超过 $1/n$ 的首项。正交投影性质给向量范数收敛。对切线变量的可测性只需两点质量谱及可测截面的取值，可同样在每枚有限中心窗上使用。

常窗 $f=1/l$ 也在允许的逼近范围，分片光滑逼近给质量上盖 $C\min(1,(lM)^{-1})$，按质量谱增长界可积分平方。因此
$$
       \|(I-P_l)Z\|^2\le a_X(l)\le
              \tfrac14\int \left|\frac{\sin(Ml)}{Ml}\right|^2
                                          d\rho_{0,X}(M)\le C/l .
$$
按 $2l e^{-tl}dl$ 积分，利用 $\int_0^\infty e^{-tl}(1-\cos(2Ml))dl/l=\log(1+4M^2/t^2)/2$，即得 (1) 末行。

## 截断核

对 $F_p(s)=p e^{-ps}$、$\sigma=\pm1$，改用
$$
 \begin{aligned}
    C_p^\sigma(l)&=e^{-pl}\zeta_l
           -J_t\int_l^\infty F_p(s)\cos(Ms)ds
           +\sigma J_w\int_l^\infty F_p(s)\sin(Ms)ds,\\
    A_p^\sigma(l)&=P_l C_p^\sigma(l),\qquad
    \Delta_{\sigma\sigma'}(p,r)
          =\int_0^\infty 2l\langle A_p^\sigma(l),A_r^{\sigma'}(l)\rangle dl .
 \end{aligned}
$$
在同一枚切线上，$Z_{\sigma p}$ 于 $I-P_l$ 上等于 $C_p^\sigma(l)$，由 (2) 及[截断稿 (3)](front.md#长度支撑和截断)中对余弦、正弦的支撑证明。$C_p^\sigma(l)$ 的平方范数为 $e^{-2pl}(a_X(l)+\|v_p\|^2)$，按 $2l\,dl$ 可积。因此有实对称的两符号 Gram 核
$$
  \boxed{\qquad
     \Delta_{\sigma\sigma'}(p,r)
       = F_X(p+r)+D[c_{\sigma\sigma'}(p,r;M)]
              -\langle\Lambda Z_{\sigma p},\Lambda Z_{\sigma' r}\rangle ,
      \qquad}                                                      \tag{3}
$$
$c$ 是[截断稿 (4)](front.md#长度支撑和截断)的两份有理核。此处只在取内积时删去了 $(I-P_l)C_p^\sigma(l)$ 的层积分，不需 $\Lambda=0$ 处的接触向量。由该稿用 02 单条式所作的有理消元，
$$
       \Delta_{++}(p,r)=F_X(p+r)
                       -\frac{2(p-r)^2}{r^2(p+r)^2}Q_X(p,r),
       \qquad
       \Delta_{+-}(p,p)=F_X(2p)-\mathcal G_X(p).
$$
$Q_X$ 涉及的接触向量由该标量配对在正长度的局部解释给出，02 的双动量式本身不要求整份接触有有限范数。由同号核及符号和、差的非负对角得 (1)。

## 等号

若 $\mathcal G_X(p)=2F_X(2p)$，则 $A_p^+(l)+A_p^-(l)=0$ 对几乎处处 $l$ 成立。于是
$$
    \|P_l\zeta_l\|\le e^{pl}
                  \left\|J_t\int_l^\infty F_p(s)\cos(Ms)ds\right\|
                         \le \|v_p\|\le C\sqrt p .
$$
由 (2) 和 $\zeta_l\perp J_t$，
$$
   \|(I-P_l)Z\|^2
      =-\langle P_l\zeta_l, J_t[\sin(Ml)/(Ml)]\rangle .
$$
若 $\mathcal G_X(p)=2F_X(2p)$ 在所有正参数成立，先取一列 $p\downarrow0$ 的共同满测 $l$，则 $P_l\zeta_l=0$，故 $(I-P_l)Z=0$。送 $l\downarrow0$ 得正长度上的 $Z=0$。两个比较函数在开半轴均实解析，因而非零情形只能在离散集上取等。这里不逐点排除孤立的等号。
