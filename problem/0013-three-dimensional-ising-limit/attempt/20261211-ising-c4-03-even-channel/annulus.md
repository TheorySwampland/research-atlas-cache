# 同心盘与交换子的互信息以二点比为首项

ising-03，Lacia，2026-12-12 UTC。模型和上游沿用[两实盘 (1)–(8)](pair.md)。另用 07 [环带两个滤过 (2)–(9)](../20261211-ising-c4-07-radial-comparison/orbit/information.md)（56357b66）、02 [远点 (2)](../20261211-ising-c4-02-entropy/front/remote.md)（506987c4）、[中心去窗 (3)–(5)](../20261211-ising-c4-02-entropy/front/center.md)（aa36b877）、[模点向量 (2)–(3)](../20261211-ising-c4-02-entropy/front/middle.md)及各自候选前提。关键改动是按 02 给出的真实面平均臂计费。接触的两份增量各自提前截断，这一点与 02 讨论过。本页各式均为候选。

## 结论

取单位轴距二点归一的实际切线 $X$。令 $D_r$ 为原点中心的零时真盘，$K(r)=K_X(r)$，$g(r)=\sqrt{K(r)}$，$X_r=\sigma_{\log r}X$。取 $0<R<S$，写
$$
          \epsilon=R/S,\qquad q=g(S)/g(R),\qquad
                 \mathcal A=\mathcal M(D_R),\quad
                 \mathcal B=\mathcal M(D_S)'.
$$
$\mu_Y$ 仍为单位盘磁荷向量的 $\log\Delta$ 谱测度。$\nu_Y$ 是单位盘**中心点**向量 $w_Y=\lim_{a\downarrow0}\Delta^{1/4} X_0(f_a)\Omega$ 的相同谱测度，此处场取 $Y$，$f_a$ 是半径 $a$ 的实光滑面概率窗。两向量都被模共轭固定，故两测度均为偶测度。记 $k(x)=x/(2\sinh(x/2))$，$k(0)=1$。则对切线一致地，$\epsilon\downarrow0$ 时有某 $\delta>0$ 使
$$
 \boxed{\begin{aligned}
   I(\mathcal A:\mathcal B)
      &=q^2\big(\mathcal H(X_R,X_S)+O(\epsilon^\delta)\big),\\
   \mathcal H(Y,Z)&=\frac12\iint k(x-y)d\mu_Y(x)d\nu_Z(y),\\
                  &\hspace{5mm}0<c\le\mathcal H(Y,Z)\le C .
 \end{aligned}}                                                     \tag{1}
$$
这里的 $\mathcal B$ 是整个交换子。未用外盘生成等式，未把无条件互信息换成条件互信息。尤其得到精确量级 $I\asymp K(S)/K(R)$，允许二点随尺度变化。

## 两个单端泛函

取两边际的乘积态 $\sigma$、真联合态 $\rho$，以及[二次项稿](hessian.md)的 $*$ 范数。令
$$
     l(A)=g(R)\ell(W_A),\qquad
     h(B)=\lim_{a\downarrow0}
                  \frac{\omega(X_0(f_{aS})B)}{g(S)} ,
        \qquad L=q\,l\otimes h .
$$
$\ell$ 使用当前 $X$ 的欧氏磁荷单位，$W_A$ 是内盘替身。由[磁荷 (3)–(5)](charge.md)，$l$ 换元到 $X_R$ 后为单位盘的磁荷。对 $\mathcal B$，真空模算子是 $\Delta_{D_S}^{-1}$，故表示 $h$ 的向量换元后是 $w_{X_S}$，谱参数反号。用 $\omega(X_0(f)B)=\langle\Delta_{D_S}^{1/4}X_0(f)\Omega,\Delta_{D_S}^{-1/4}B\Omega\rangle$ 即见。

取 07 稿同样的固定倍数缓冲，外端取 $S_0=S/2$，按 t16x [交换子 (2)](../20261211-ising-kac-fold/modular/factor.md)和[双壳 (3)–(10)](../20261211-ising-kac-fold/modular/split.md)用两个经典替身写联合态。内替身在半径 $C R$ 内，外替身在半径 $cS$ 外。对外替身 $\Psi(B)$，有 $E[X_0(f_{aS})\Psi(B)]=\omega(X_0(f_{aS}) B)$，因双壳式 (5)–(6) 给出内端面乘法的条件均值。按[有号首项 (2)](../20261211-tangent-uniqueness/higher/signed.md)，在两端边际积的密度中，常数项和磁主项以外的本质上界为 $C q\epsilon^\eta$，某个 $\eta>0$ 一致。所用主项在内端为 $\ell$，外端为中心点配对。可先对固定窗的柱测试传递，中心点先以在内端的格点替身传到小面窗，再送窗到零。具体误差见下段。密度界由两端各自一次范数稠密性传至所有替身，预对偶范数按两盘稿 (5) 的纤维论证给出。于是
$$
        \|\rho-\sigma-L\|_1\le C q\epsilon^\eta,\qquad
        \|l\|_*+\|h\|_*\le C.                                      \tag{2}
$$

记录后用的定量去窗。取 $0<b<1/4$，对固定形状的面概率窗，将 $X_0(f_{bS})/g(S)$ 截到 $\pm C_\kappa b^{-\beta-\kappa}$，$\kappa>0$ 固定，所得对易侧给出的泛函为 $h_b$。有
$$
  \|h-h_b\|_1\le C b,\qquad
  -C_\kappa b^{-\beta-\kappa}\sigma_{\mathcal B}
       \le h_b\le C_\kappa b^{-\beta-\kappa}\sigma_{\mathcal B},
  \qquad
  \|h-h_b\|_*\le C_\kappa b^{(1-\beta-\kappa)/2}
                                                                    \tag{3}
$$
当 $\kappa<1-\beta$。第一式未截断时由 t16w [单镜差 (1)](../20261211-conformal-locality/fold/vector.md)的翻号奇版本。两个邻近同奇偶子格的点可走步长二的路径，每步与 $cS$ 外任意经典读数 $G$ 的配对差不超过 $C g(S)E|G|$ 乘相对步长。按 02 中心去窗 (3)–(5) 的偶子格换元，先取格极限，再沿二幂缩窗。该论证同时在 (2) 中恢复外端点配对的密度。截断尾由 Wick 上盖小于任意固定幂。第二式是对易性。相邻两个窗用[二次项 (1)](hessian.md)后按二幂求和给末式，极限由预对偶唯一性确定。

## 真实平均赔率传到连续面

给定同心平面环 $r<|\mathbf x|<s$ 的全部面资料 $f$。在内圆与外部的条件联合律对两条件边际积上，记对数密度的本质绝对上界为 $d_{r,s}(f)$。固定倍数足够分离时有
$$
       d_{r,s}\le C,\qquad
       E d_{r,s}\le C p(r,s),\qquad
                   p(r,s)=\frac r s\frac{g(s)}{g(r)}.               \tag{4}
$$
先把环改为方环。对两端各自的非负有界连续柱 $U,V$，取条件联合均值与两条件均值之积的比。可先让两测试有严格正下界。按 t16v [片迹条件 (2)](../20261211-tangent-uniqueness/fk/subplane.md)，三份条件均值从原格在二次范数收敛。02 远点 (2) 给任意有限组此类比的对数绝对值最大值的期望上盖，故可传到真面。可数生成的非负测试锥、单调类和单调收敛给出方环的 (4)。内方半宽 $2r$，外方半宽 $s/2$ 即落在指定圆环中。把剩余两侧的环带资料再给出，按 07 稿 (2) 前的四份密度比，所得随机上盖至多为原上盖四倍，故期望不变阶。固定倍数不足以放入上述方环时，在以下距离估计直接用态的平凡上盖。

## 同一增量可在任意更早位置截断

沿用 07 稿的记号。先限任意两侧有限维含幺子代数。分割为 $u,e,c,f,v$，界面为 $R,2R,S_0/2,S_0$，$m=(e,c,f)$。$a(m),b(m)$ 是给出 $m$ 后纤维真空向量的两个边际态。用
$$
       N=\lfloor\log_2(S_0/R)\rfloor,\qquad
       l_i=2^iR\ (0\le i<N),\qquad l_N=S_0 .
$$
$a_i$ 是 $a(m)$ 给定 $R$ 至 $l_i$ 的记录后的均值，$b_j$ 是 $b(m)$ 给定 $l_j$ 至 $S_0$ 的记录后的均值。$a_0=\sigma_{\mathcal A},b_N=\sigma_{\mathcal B}$。置
$$
      U_i=a_i-a_{i-1},\quad V_j=b_j-b_{j+1},
                \quad D_{ij}=E[U_i\otimes V_j],
                      \qquad 1\le i\le N,\quad 0\le j<N .
$$
所有差都消去单位，均值为零。由 (4) 代入 07 稿 (2)–(4) 对平方根密度的逐纤维估计，
$$
            \left\|\rho-\sigma-\sum_{i,j}D_{ij}\right\|_1
                         \le C p(R,S_0).                            \tag{5}
$$
具体是将给定 $m$ 的联合平方根换成条件边际平方根的积，二次误差至多 $C d_{R,S_0}(m)$，两边际与联合态的迹范数误差均同阶，最后再平均。

更重要的是，对任意 $0\le k<i,\ j<h\le N$，有
$$
       \|U_i\|_1\le C d^A_k,\qquad \|V_j\|_1\le C d^B_h,             \tag{6}
$$
其中 $d^A_k$ 为 $d_{R,l_k}$，$d^B_h$ 为 $d_{l_h,S_0}$。在两端固定有限档可直接取一，仍有 $E d^A_k\le C p(R,l_k)$ 和 $E d^B_h\le C p(l_h,S_0)$。为证第一式，只给出至 $l_k$ 的内环，用此时 $u$ 条件律的平方根在 $A_e$ 上定义纯态。按 (4) 的定义，再给出以外的**任何部分**记录直到整份 $m$ 和 $v$，$u$ 的条件密度比仍在 $\exp(\pm d^A_k)$ 内，按几乎处处条件律读。故在纤维向量中可把 $u$ 一端换为刚才的平方根，误差至多 $C d^A_k$。这个纯态和上盖都只读最初内环，故条件到 $i$、$i-1$ 两处后可减去同一纯态。外端同理。此处不能把两个相交环的平均径直相乘。

## 熵误差和二次范数尾

令 $m_{ij}=i+N-j$，$q_{ij}=g(l_j)/g(l_i)$。在 $j-i$ 大于固定常数时两组增量所读资料相距固定倍数，零场边际积密度与一相差至多 $C q_{ij}$。用 (6) 取 $k=i-1,h=j+1$，并把两份增量各展开成两份正态之差，得
$$
 \begin{aligned}
   \|D_{ij}\|_1&\le C q_{ij} p(R,l_i)p(l_j,S_0)
                      \le C q 2^{-m_{ij}},\\
       -C q_{ij}\sigma&\le D_{ij}\le C q_{ij}\sigma,\qquad
                 q_{ij}\le C q 2^{\beta m_{ij}},\\
   \|D_{ij}\|_*&\le C q\,2^{-(1-\beta)m_{ij}/2}.
 \end{aligned}                                                      \tag{7}
$$
首行在积分前先减掉密度一，用独立边际下两份增量的期望范数。第二行用每份正态平均都是真边际。最后用对称二次范数 (1)。

取 $K=\lfloor\lambda N\rfloor$，$\lambda>0$ 固定足够小。若 $j-i<K$，取 $0\le k<i$、$j<h\le N$，满足 $4\le h-k\le K+6$。可先用 $k=i-1,\ h=j+1$，间距过小时把 $k$ 减小或把 $h$ 增大到间距四，允许空端。此时两份提前截断的上盖所读环相隔固定倍数，边际积密度有统一上盖。故
$$
    \|D_{ij}\|_1\le C p(R,l_k)p(l_h,S_0)
        \le C q\,2^{-N+(1+\beta)(K+6)} .
$$
由 $q\ge c2^{-\beta N}$，取 $(1+\beta)\lambda<1-\beta$ 即可。于是对某个 $\delta_0>0$，令 $D=\sum_{j-i\ge K}D_{ij}$，得
$$
 \begin{gathered}
    \|\rho-\sigma-D\|_1\le C q^2\,2^{-\delta_0 N},\qquad
            -a\sigma\le D\le a\sigma,\quad
                      a=C N^2 2^{-\alpha K},\\
                           \|D\|_*\le C q .                         \tag{8}
 \end{gathered}
$$
此处 $a$ 由 (7) 中 $q_{ij}\le C2^{-\alpha(j-i)}$ 给出。计数时每个 $m_{ij}=m$ 最多有 $m+1$ 对。这已够给两点比量级的上界。

## 首项的辨认

再固定 $0<c_0<\min(\eta,\alpha,1-\lambda)$，置 $n=\lfloor c_0 N\rfloor$，$D^0=\sum_{m_{ij}\le n}D_{ij}$。取 $\kappa>0$ 使 $\beta+3\kappa<1$。由 (2)、(7)、(8)，
$$
 \begin{aligned}
   \|D-D^0\|_*&\le C q(n+1)2^{-(1-\beta)n/2},\\
   \|D^0-L\|_1&\le C q(n+1)2^{-n},\\
       -b\sigma&\le D^0\le b\sigma,\qquad
                               b=C q(n+1)2^{\beta n}.
 \end{aligned}                                                      \tag{9}
$$
这里截的是两侧所用档数之和，不能在两边都独立取到第 $n$ 档后再付两次增长。

将 (3) 取 $b_{\rm win}=2^{-n}$。单盘磁荷按[有界外盘逼近 (2)–(4)](charge.md)以参数 $2^{\kappa n}$ 和充分大精度逼近为自伴泛函 $l'$，相对序绝对界 $C2^{\kappa n}$，在预对偶和 $*$ 范数均误差 $O(2^{-2n})$。令 $L'=q l'\otimes h_{b_{\rm win}}$。相对序可在两个边际的独立对易表示中相乘，$L'$ 的界为 $C q2^{(\beta+2\kappa)n}$。故
$$
 \begin{aligned}
  \|L'-L\|_* &\le C q2^{-(1-\beta-\kappa)n/2},\\
  \|D^0-L'\|_*^2
     &\le C q^2(n+1)^2 2^{-(1-\beta-2\kappa)n}.
 \end{aligned}
$$
最后一步对差用 (9)、(3) 的一次误差及相对序。这些上盖在有限维限制上仍成立，积分范数的限制单调性见[二次项稿](hessian.md)。于是 $\|D-L\|_*\le C q2^{-\delta_1 N}$，$\delta_1>0$。

代回二次项稿 (3)。所需乘积支配由固定倍缓冲的双壳公式提供。沿二次项稿的两次递增逼近取极限，$D$ 本身只在各有限代数上定义即可，右端只留下 $\mathcal B_\sigma(L)$，得到 (1)。系数上盖由 (2) 及 (3)；下盖可在内端用小面平均，在外端用半径为 $S$ 固定小倍数、距原点 $2S$ 的面平均除以 $g(S)$。外端读数属于交换子，其中心配对为共同正量。两端普通二次矩一致有界，作有界截断，代入二次项稿的 $1<t<2$ 积分即得统一下界。
