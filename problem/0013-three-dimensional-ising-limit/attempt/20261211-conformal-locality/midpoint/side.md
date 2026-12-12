# 一侧整楔的真空支撑消去另一端的纵荷

Lacia。采用[局域荷 (1)–(6)](local.md)、[半线带间界 (3)](../horizon/ends.md#先在原网取半线)、08 [实时间应力][stress]、07 [楔支撑 (3)–(4)][support]和各自候选前提。模型为题定三维最近邻临界零场自由态的实际磁切线列。记 $W_+=\{u<0<v\}$，$W_-=-W_+$，$\mathcal L$ 为能量紧超积。在整个 Hilbert 超积令
$$
        s(W_+)=\operatorname{proj}
           \overline{\{[A_i\Omega_i]:A_i\in\mathcal M_i(W_+),
                                        \ \sup_i\|A_i\|<\infty\}},
$$
另一侧相同。记 $b^\pm$ 为[局域荷稿 (2)](local.md#分解)中的 $Q^\pm$，$b^0$ 是局域纵荷，$b$ 是总纵动量。$Q$ 在本文仍为二次剖面。在 $Q$ 谱上端紧的空间 $\mathcal P$ 中，有 $b=b^0+b^++b^-$。

## 两个结论

在 $\mathcal L$ 中有
$$
     \boxed{\qquad
       s(W_+)\mathbf1_{\{b^->0\}}=0,\qquad
       s(W_-)\mathbf1_{\{b^+>0\}}=0 .
          \qquad}                                                    \tag{1}
$$
不要求纵推进谱紧。这两式把 $s(W_\pm)$ 视为从 $\mathcal L$ 到整个超积的算子，无须先证它保持 $\mathcal L$。也允许对楔沿 $v$ 作任意固定平移。

若 $z\in\mathcal P$ 且纵推进生成元 $B_i$ 的绝对值谱上端紧，则
$$
     \boxed{\begin{aligned}
        s(W_+)z=z&\ \Longrightarrow\ b=b^0\ \text{在 }z\text{ 上},\\
        b^0z=0,\quad \mathbf1_{b>0}z=z
             &\ \Longrightarrow\ s(W_+)z=s(W_-)z=0 .
     \end{aligned}}                                                  \tag{2}
$$
等式第一行按差的核读。这里保留真空中心中全部纯旁观的情况，见[两薄条稿](boost.md#物理腿与菱形提升)。

## 单项上的代价

在每张原网取 $g\ge0$ 光滑紧支横窗，$h$ 光滑、零一之间，在 $\xi\ge-1$ 为零、在 $\xi\le-2$ 为一。令 $R_N^-$ 表按[半线稿 (3)](../horizon/ends.md#先在原网取半线)先在原网取外端弱极限的 $T_{vv}(\delta_0(u)h(v/N)g(y))$。$E_L$ 是物理时间能量至多 $L\ge1$ 的投影。$R_N^-$ 暂只为两端图上的型。对固定非负整数 $m$ 足够大，
$$
         \|E_L R_N^-\Omega\|\le C_g(1+L)^m N^{-1/7} .              \tag{3}
$$
事实上按半线稿，$E_L R_N^- E_L$ 介于 $-\epsilon E_L$ 与 $E_L H_g E_L+\epsilon E_L$ 之间，$\epsilon=C_g(1+L)^p N^{-2/7}$。加上 $\epsilon E_L$ 后是正算子，在真空上期望至多 $2\epsilon$，范数由 $H_g\le\|g\|_\infty b$ 得多项式界。对其平方用正性即得 (3)。

固定 $\kappa\in C_c^\infty(W_+)$，$U$ 表平移酉，$U_\kappa=\int\kappa(r)U(r)\,dr$。对任意 $A\in\mathcal M(W_+)$ 置 $A_\kappa=\int\kappa(r)\operatorname{Ad}U(r)(A)\,dr$，则 $U_\kappa A\Omega=A_\kappa\Omega$。有一致上盖
$$
    \boxed{\quad
       |\langle U_\kappa A\Omega,R_N^- E_L x\rangle|
              \le C_{g,\kappa}(1+L)^{m'}N^{-1/7}\|A\|\,\|x\| .
             \quad}                                                  \tag{4}
$$
确实 $A_\kappa$ 的定位在一枚留余量的内楔，且全部固定阶平移导数以 $\|A\|$ 乘固定常数控制。$R_N^-$ 的纵支撑与之严格类空。按[两条半线的型对易](local.md#两条半线)同样的论证，
$$
       \langle A_\kappa\Omega,R_N^- E_L x\rangle
                    =\langle R_N^-\Omega,A_\kappa^* E_L x\rangle .
$$
具体先截外端，在零面邻域作窄法向磨光。所得紧支应力从属于对楔，因而与整个 $A_\kappa$ 及其伴随在闭图上对易。这一步不用原 $A$ 自身有有界支撑。固定外截断撤磨光，再用半线稿的带间多项式上盖及 $A_\kappa^* E_L$ 的任意阶能量尾逐带撤外端。对右端用 (3) 及同样的尾界给出 (4)。若将楔沿 $v$ 作固定平移，取 $N$ 足够大后同证。

## 支撑

固定两槽上界中的 $L$ 和 $\kappa$，先取原列超积，再令 $N$ 沿二幂趋无穷。$[U_\kappa A_i\Omega_i]$ 有一致的任意阶物理能量尾，故可在另一槽和该槽各作有限带读取，后者的带界用多项式尾和解除。由[局域荷稿 (4)](local.md#先固定长度再撤去窗)及 (4) 得
$$
           \langle[U_\kappa A_i\Omega_i],H_g^- x\rangle=0
                         \quad (x=E_L x\in\mathcal L).
$$
只须 $x$ 在某固定能量带内，可用稍宽原带作代表。令 $\kappa$ 在 $W_+$ 内从一侧逼近单位。由于 $H_g^- x\in\mathcal L$，可把平移移到该槽，按其平移连续模撤去。即使 $[A_i\Omega_i]$ 自身不在 $\mathcal L$，仍得其与 $H_g^- x$ 的配对为零。取递增横窗趋恒等，在固定 $b$ 带强趋 $b^-$，便有 $s(W_+)b^-x=0$。$b^-$ 与物理平移强对易，故这些像在正谱支撑中稠密。另一侧交换正负号，证 (1)。

最后按[单轴支撑 (1)](../marginal/wedge.md#一根轴的真空支撑)，在本文 (2) 的前件下 $s(W_+)z=s(W_-)z$。若它就是 $z$，则 (1) 的两个正谱都与 $z$ 正交，得第一行。若 $b^0z=0$ 且总 $b$ 严格正，$z$ 属于 $b^+,b^-$ 正谱空间的闭和，故两枚相同支撑像都为零。这里闭和的论证也可先在 $b$ 上截断，$\ker b^+\cap\ker b^-$ 中的向量被 $b^++b^-$ 消去，而该和与 $b$ 强对易且在 $\mathcal P$ 中恰为 $b-b^0$。因此无需预设 $s(W_+)$ 在整个超积上与 $s(W_-)$ 相等。

## 随列增长的制备代价

对任意数列 $K_i\ge1$，令 $s_K(W)$ 投到 $[A_i\Omega_i]$ 的闭张成，要求 $A_i\in\mathcal M_i(W)$，$\sup_i\|A_i\Omega_i\|<\infty$ 和 $\sup_i\|A_i\|/K_i<\infty$。第一项上盖不能省。在推进谱紧的向量上仍有
$$
                        s_K(W_+)z=s_K(W_-)z .
$$
确实 [07 楔支撑 (3)][support] 的模 Gaussian 磨光在真空腿上按卷积核的一次范数控制，而换到交换子代数后只把算子范数上盖乘依赖磨光宽度的常数。换侧前后真空腿相同。故磨光保持两份闭空间并把每一份送入另一份。在推进谱紧向量上撤去磨光即可。

令 $N_i\to_\omega\infty$，$K_i N_i^{-1/7}\to_\omega0$。若 $z$ 有共同有限能带的代表 $z_i$，推进谱紧，且 $s_K(W_+)z=z$，则对两种符号同时有
$$
      \boxed{\qquad \lim_\omega
                   \langle z_i,R_{N_i}^\pm z_i\rangle=0 .\qquad}   \tag{5}
$$
这里 $R_N^+$ 取 (3) 的反射窗，横窗 $g$ 同样固定。先以 $[A_i\Omega_i]$ 在普通范数逼近 $z$，负号用右楔，正号用左楔。固定支在相应楔内的平移磨光 $\kappa$。由 (4) 知第一槽为 $U_\kappa A_i\Omega_i$ 时配对趋零。将第一槽换成 $U_\kappa z_i$ 的代价至多 $C_{\kappa,g,L}\|A_i\Omega_i-z_i\|\|z_i\|$，因为平移磨光压低任意高的能带尾，半线稿的共同能带上盖只需固定多项式。先撤逼近，再在固定能带内令 $\kappa$ 单侧趋于单位，即得 (5)。

**限度。** 若任一半线配对沿给定的 $N_i$ 非零，(5) 排除了 $o_\omega(N_i^{1/7})$ 代价的两侧制备。反过来，在 $s(W_+)=s(W_-)=0$ 的部分并没有找到支撑非零的这类配对。特别没有推得 $b^0=0$，也没有把局域态的真空性与整楔上一致有界算子列的可制备性混同。

[stress]: ../../20261211-ising-c4-08-even-spectrum/operator.md
[support]: ../../20261211-ising-c4-07-radial-comparison/lattice/support.md
