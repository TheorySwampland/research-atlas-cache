# 角调制去掉精确二位置传播

Lacia，`ising-02`。沿用[内向波稿](incoming.md)的模型、记号与候选上游。在伸缩不变概率和增广网上，取有限剪切谱、$d\ne0$，仅讨论 $d$ 的角谱几乎处处恰有两位置的分支。实角窗 $h\in C_c^\infty(I)$，$I\Subset(0,\pi)$，令 $a=hd\ne0$。仍写 $x=\lambda>0,\ H=\mathsf M^2,\ J=\mathsf M S,\ C_t=\cos(t\mathsf M)$，$T=iC,\ \mathcal V=\operatorname{Dom}\mathsf M,\ \mathcal V_A=\operatorname{Dom}\sqrt{1+A}$，内积第二槽线性。$\mathcal E$ 为 07 [乘子链稿](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)的原测试及其光滑乘子包络。

## 结论

**只取[内向波稿较弱条件](incoming.md#所需的较弱条件)的后两条，已不可能成立。** 具体说，假设如下。

* 任意由 $A,T$ 组成的有序乘积 $W$，若含至多两枚 $A$ 和任意 $l$ 枚 $T$，则 $Wa$ 有普通代表、属于 $\mathcal V_A$，且 $\|Wa\|\le C_0^{l+1}$。代表对全角型域读取。
* 任意 $\epsilon>0$ 有 $\|e^{sT}a\|_{\mathcal V_A}\le C_\epsilon e^{\epsilon |s|}$，$s\in\mathbb R$。

下面证明矛盾。无需精确传播假设，也不取 $J(fa)$ 的普通图条件。例之一是仅有两枚 $A$ 的字词界，再有某一整数 $m>C_0$ 满足 $\|A^m T^l a\|\le C_m C_0^l$ 对所有 $l$ 成立。在这个例子中插值先给增长指数 $C_0/(2m)<1/2$，未必给第二条。末节说明所需的指数放宽。

## 在角导数小的区域调制

按[内向波稿 (4)](incoming.md#转动差式在到达零长度前成立)，在任一正紧长度带上取光滑有限位置读数 $\Theta$ 恢复角 $\theta$。记 $K=[J,\Theta]$，对箱内 $v=f a$，$f$ 光滑紧支，有
$$
      v,\Theta v\in\mathcal D,\quad
      Kv=f'a+f c/x,\qquad c=h(d+u_\psi),\quad
                      \mathcal D=\{z\in\mathcal V:Jz\in\mathcal V^*\}.
                                                                    \tag{1}
$$
$c$ 由 08 [调和转移 (1)](../../20261211-ising-c4-08-even-spectrum/crest/transfer.md#结论)提供，允许保留相对 $\sigma_d$ 奇异的分量。在 $\mathcal E$ 及上述 $v$ 上均使用 07 乘子链，包括应力波 $Z$ 上的[零参数版](../../20261211-ising-c4-08-even-spectrum/rotation/radius.md#乘子极化)。$\mathcal B$ 表 07 [内部二重转动式 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/internal.md#结论)及其乘子链延拓。二位置盒内 $\mathcal B(\Theta,\Theta)=0$，若 $P$ 恢复径向函数则 $\mathcal B(\Theta,P)=-P'$、$\mathcal B(P,P)=0$。

对实读数 $F=F(\mu(\varphi_1),\ldots,\mu(\varphi_m))$，$\varphi_i$ 是紧支光滑剖面，写
$$
     L F(y)=\sum_i F_i\varphi_i(y),\qquad
     D F(y)=\sum_i F_i\varphi_i'(y),\qquad
     \Gamma_F=\mu((D F)^2)-\mu(D F)^2 .
$$
这里 $D$ 只在 $y$ 变量求导。$\Theta$ 可选到使
$$
                      R=\mu((D\Theta)^2)
$$
在所用二位置大盒内恒零。用正位置上平顶恒一、负位置上恒零的光滑紧支剖面读出 $w$，接上 $\theta=2\arcsin\sqrt w$ 的光滑延拓即可。当初始长度趋大，始终按[内向波稿的接收窗延拓](incoming.md#转动差式在到达零长度前成立)在固定接收盒的完整读数邻域保持同一枚 $\Theta$。拼接窗的导数乘的是两延拓的差，在交叠的二位置盒上为零，所以 $R=0$ 仍成立。只需覆盖当次有限传播范围，均在正长度紧带。

有
$$
 \mu((D R)^2)\le C R,\qquad
  |\mathcal B(F,G)|\le C\sqrt R\qquad(F,G\in\{\Theta,R\}).             \tag{2}
$$
确实
$$
      D R=2(D\Theta)\sum_i\Theta_i\varphi_i''
              +2\sum_{ij}\Theta_{ij}\mu((D\Theta)\varphi_i')\varphi_j' .
$$
第一式由 Cauchy 及有界性。第二式用
$$
     \mathcal B(F,G)=\mu(y\,D F\,D G)
       -\operatorname{Cov}_\mu(D F,L G)-\operatorname{Cov}_\mu(D G,L F) .
$$
所有导数的 $y$ 支撑在固定紧带，这里的常数允许依赖当次坐标盒。

取实 $\chi\in C_c^\infty$，在零邻域恒一，在 $[2,\infty)$ 为零，$0\le\chi\le1$。置
$$
                   M_n=e^{in\Theta}\chi(nR),\qquad n\ge1 .
$$
作为 $\Theta,R$ 的函数，$M_n$ 及其任一阶偏导除以对应的 $n$ 次幂后，模一致有界，质量梯度平方至多 $C n$。因为在支撑处 $R\le2/n$，由 (2) 即得。对这些乘子 $m_n$，有
$$
         \|m_n z\|_{\mathcal V}\le
                    C\big(\|z\|_{\mathcal V}+\sqrt n\|z\|\big).      \tag{3}
$$
对实部和虚部分开用 07 [光滑函数末段的互补测试](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#迭代与光滑函数)，在二重交换子中直接代入梯度上界。乘上任一固定光滑读数及 $e^{ikX}$，$X$ 是固定光滑实读数时，(3) 的 $\sqrt n$ 可换成 $\sqrt n+k$，$k>0$。对任一固定 $\ell\in\mathcal V^*$，这些乘子作用后的对偶范数为 $o(\sqrt n+k)$，由普通空间的逼近和一致的普通上界可知。

## 调制后内向波的余项

取 $g$ 光滑紧支于正长度，$a_0=a$ 或 $Ta$，置 $v_k=e^{ikx}g(x)a_0$。取 $s$ 在一枚紧正时间段内，$\sup s<\inf\operatorname{supp}g$。角坐标盒覆盖对应的整个传播范围。令 $\mathcal W_k(s;g,a_0)$ 为[内向波稿 (7)](incoming.md#内向波的两项展开)去掉余项的两项展开，即含两条射线的首项和 $1/k$ 修正。对所有 $n\ge0$ 有
$$
   C_s(e^{in\Theta}v_k)
          =e^{in\Theta}\mathcal W_k(s;g,a_0)+R_{k,n}(s),\qquad
    \sup_{n,s}\|R_{k,n}(s)\|_{\mathcal V}=O(k^{-1}),\quad
    \sup_{n,s}\|R_{k,n}(s)\|=o(k^{-1}).
                                                                    \tag{4}
$$
左侧没有假设仍在二位置上。

事实上 $\mathcal W_k$ 的每项都是二位置支撑的质量图向量。由 02 [角型引理](../seam/connection.md#一个角型引理)对物理质量型的应用，$\Gamma_\Theta=0$ 在这类向量上给 $[H,e^{in\Theta}]z=0$ 于 $\mathcal V^*$，证明见[两列稿的波动交换](word.md#差式与波动方程的交换)。若 $Hz$ 普通，该等式即给 $H$ 的强作用。因此调制后的近似波的初值仍精确，残差只是原残差乘 $e^{in\Theta}$，普通界一致。由正弦商积分得 (4) 的质量图估计。

验证普通小量需要对每个固定残差振幅 $z$ 有
$$
              \sup_n\|e^{ikx}e^{in\Theta}z\|_{\mathcal V^*}
                                      \longrightarrow0 .           \tag{5}
$$
这类 $z$ 的值在至多含两个 $A$ 的字词的普通闭包，故可先用光滑径向紧带函数乘单枚字词向量逼近，误差对 $n,k$ 一致。在这些逼近向量上，$z\in\mathcal V$，若 $X_0$ 为真长度的有界光滑截断，在大带等于 $x$，则
$$
                       [H,X_0]z=-2(\partial_x+T/x)z
$$
为普通向量。由 08 [径向型 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#结论)在紧带分部可见，未要求 $A$ 再作用一次有普通代表。$z_n=e^{in\Theta}z$ 满足 $\|z_n\|_{\mathcal V}=\|z\|_{\mathcal V}$，且 $[H,X_0]z_n=e^{in\Theta}[H,X_0]z$，因为混合质量梯度在二位置上为零。现在
$$
       H e^{ikX_0}z_n=e^{ikX_0}\big(Hz_n+ik[H,X_0]z_n+k^2z_n\big).
$$
左端在 $\mathcal V^*$ 范数为 $O(k)$，右边前两项合计也是 $O(k)$，均对 $n$ 一致，故得 (5)。对时间积分用支配收敛，正弦商从 $\mathcal V^*$ 到普通空间有一致上界，即得 (4) 第二个界。积分的时间上端可统一换成所用时间段上端来估计，因而也对 $s$ 一致。

## 第一槽的二阶项

给定 $u\in\mathcal E$，取 $P_k=e^{ikX}p_0$，其中 $X,p_0$ 为固定实光滑有限读数，在盒内恢复真长度 $x$ 和接收窗 $p(x)$。可令 $\|p_0\|_\infty\le C_p$ 与大盒大小无关，恢复后作光滑有界值截断即可。以下设
$$
             n=k^2,\qquad u_n=M_n P_k u,\qquad u_0=P_k u .
$$
这里 $k$ 可取正整数。则
$$
              J u_n=r_{k,n}+s_{k,n},\qquad
            \|r_{k,n}\|_{\mathcal V^*}=o(k^3),\quad
                       \|s_{k,n}\|=O(k^3).                         \tag{6}
$$
$Ju_0$ 也满足同一上盖。确实对 $\Theta,R,X,p_0$ 用 07 乘子链。一阶偏导至多多一份 $n$ 或 $k$，由 (3) 及其后对固定对偶向量的小量可将它们与零阶项一起放入 $r_{k,n}$。二阶项均为普通向量。含 $X,p_0$ 的项至多 $O(nk+k^2)$。两次偏导都在 $\Theta,R$ 上时，系数至多 $O(n^2)$，但支在 $R\le 2/n$，按 (2) 还须乘 $O(n^{-1/2})$。这给 $s_{k,n}$ 的界。

给定实光滑时间窗 $\rho$ 支在上节时间段内，取
$$
   \Phi_k=\int\rho(s)e^{-iks} C_s\,ds,\qquad
   V_k(g,a_0)=\int\rho(s)e^{-iks}\mathcal W_k(s;g,a_0)\,ds .
$$
$\Phi_k$ 从普通空间到 $\mathcal V$ 的范数为 $O_\rho(k)$，普通算子范数至多 $\|\rho\|_1$，伴随同理。由 (4)、(6)，写 $v=v_k$ 且取 $a_0=a$，$V_k=V_k(g,a)$，则
$$
 \begin{split}
 \langle Ju_n,\Phi_k e^{in\Theta}v\rangle
           &=\langle J(P_k u),V_k\rangle
                      -in\langle K(P_k u),V_k\rangle+o(n),\\
 \langle Ju_0,\Phi_k v\rangle&=\langle J(P_k u),V_k\rangle+o(n).
 \end{split}                                                        \tag{7}
$$
这里两种范数分别给 $o(k^3)O(k^{-1})$ 和 $O(k^3)o(k^{-1})$。核对第一行主项时，$\chi(nR)$ 在 $V_k$ 所见的完整读数邻域恒一，可由 08 [转动局部性 (3)](../../20261211-ising-c4-08-even-spectrum/crest/transfer.md#转动的局部性)去掉。再按 07 乘子链，$n^2$ 项含 $\mathcal B(\Theta,\Theta)$，在 $V_k$ 上为零。$-in$ 的符号来自第一槽反线性。

## 第二槽只用图对偶

由 (1) 与二位置乘子链，
$$
       J(e^{in\Theta}v)=e^{in\Theta}(Jv+in Kv),\qquad
       Jv=e^{ikX}\big(J(g a)+ik[J,X](g a)\big) .                   \tag{8}
$$
括号里 $J(g a),[J,X](g a)$ 均为固定 $\mathcal V^*$ 向量。由于 $R=0$ 在初始二位置盒上，$\chi(nR)Jv=Jv$，仍用转动局部性。故
$$
        |\langle u_n,\Phi_k e^{in\Theta}Jv\rangle|=o(n),
              \qquad |\langle u_0,\Phi_k Jv\rangle|=o(n) .           \tag{9}
$$
确实将 $e^{-ikX}\overline{M_n}\Phi_k^*u_n$ 与 (8) 的两枚固定向量配对。该测试在普通空间一致有界，在 $\mathcal V$ 范数由 (3) 至多 $O(k)$，与每枚固定对偶向量的配对因此为 $o(k)$。无调制的测试同理。时间滤波用在这里，没有把 $Jv$ 当成普通向量。

将 (7) 两行的 $J$ 分别移到第二槽，使用强对易及 $\Phi_k$ 对每个固定 $k$ 的质量平滑性。减两式消去 $\langle J(P_k u),V_k\rangle$，再用 (8)–(9)，得
$$
       \langle K(P_k u),V_k\rangle
               +\langle u_n,\Phi_k e^{in\Theta}Kv\rangle=o(1).
                                                                    \tag{10}
$$

## 长行程恢复第二列

固定接收窗 $p$，取 $\rho\ge0$、$\int\rho=1$，支在 $(t-\delta,t+\delta)$，$t$ 充分大、$\delta>0$ 小于接收窗支撑下端的四分之一。取实 $\eta$ 紧支在 $(\delta,\infty)$，在接收窗的 $\delta$ 邻域为一，置 $g(y)=\eta(y-t)$。在 (10) 用
$$
   K(P_k u)=P_k Ku-\mathcal B(\Theta,P_k)u,\qquad
   Kv=ik v+ e^{ikx}g'a+e^{ikx}g c/x .
$$
在两项含 $a$ 的波上代入 (4)。即使是 $ik$ 倍，普通余项也为 $o(1)$。$\overline{P_k'}$ 的 $-ik$ 与 $ik$ 精确相消，因为 $V_k$ 的角支撑为二位置，调制相位也在两槽抵消，$\chi(nR)=1$。在接收窗，内向首项来自 $y=x+s$，外向项为零，$g'(x+s)=0$。留下的 $1/k$ 修正在去振荡后于 $\mathcal V$ 中趋零，由[内向波稿 (7)](incoming.md#内向波的两项展开)的显式振幅可见。对含 $c$ 的波只用普通范数上盖。先令 $k\to\infty$，得到
$$
 \begin{split}
      &\left|\langle Ku,p x^{-T}Y_t\rangle+
                  \langle u,p' x^{-T}Y_t\rangle\right|
                 \le \frac{2 C_p\|u\|\|\eta\|_{L^2}\|c\|}{t},\\
      &\hspace{25mm} Y_t(x)=\int\rho(s)(x+s)^T a\,ds .              \tag{11}
 \end{split}
$$
这里 $\langle Ku,\cdot\rangle$ 在接收窗用同一枚固定延拓。其余常数中，只有 $C_p$ 需要对坐标恢复取一致上界。对固定 $t$ 取时间近似单位，$Y_t$ 在所需图内趋于 $(x+t)^T a$，由第一条的字词级数立即可见。因此 (11) 给出[内向波稿 (9)](incoming.md#长行程下的转动差)所需的同阶上盖。依该稿的[双侧 Laplace 唯一性](incoming.md#双侧-laplace-唯一性)及在 $t=0$ 用 (1) 的斜对称性，得到
$$
                                  c=Ta .                            \tag{12}
$$

## 首阶修正仍可保留

设 $u=e^{ikx}p(x)a,\ v=e^{iky}g(y)a$，用[内向波稿末节](incoming.md#首阶修正给出的常微分方程)的接收窗与发送窗，$\rho$ 支在 $t=y_0-x_0>0$ 的小邻域。现在对固定 $k$ 可让 $n\to\infty$，不再约束 $n=k^2$。将 $J$ 在
$$
                  \langle J(e^{in\Theta}u),\Phi_k e^{in\Theta}v\rangle
$$
移到第二槽，除以 $in$。不含 $n$ 因子的 $Ju,Jv$ 两项趋零，因为 $\|e^{in\Theta}Ju\|_{\mathcal V^*}=O_k(1+\sqrt n)$，用 $\chi(nR)Ju=Ju$ 和 (3) 即可，$Jv$ 同理。因此
$$
 \lim_{n\to\infty}\big(
       \langle e^{in\Theta}Ku,\Phi_k e^{in\Theta}v\rangle+
       \langle e^{in\Theta}u,\Phi_k e^{in\Theta}Kv\rangle\big)=0 .
$$
按 (12) 把 $K$ 换为 $D_0=\partial_x+T/x$。先抵消 $ik$，在余下的两份波上用 (4)。右端初值只需 $g a$ 及 $g'a+(g/y)Ta$ 的调制。误差普通范数均为 $o(k^{-1})$，对 $n$ 一致，主项中两份角调制恰抵消。此时送 $k\to\infty$，可完整保留 $1/k$ 修正。具体按[内向波稿 (7)](incoming.md#内向波的两项展开)写 $Q(x)=x^T(A-1/4+T^2)x^{-T}/x^2$，零阶项对每个 $s$ 径向分部为零，下一阶给
$$
  \int\rho(s)\int
       \langle x^T p(x)a,\ (Q(x+s)-Q(x))(x+s)^T g(x+s)a\rangle\,dx\,ds=0 .
$$
因为 $e^{-iks}$ 恰消内向波带来的时间相位。取任意 $\rho$ 或取近似单位，即为该稿末节的逐时式，得到 $\langle a,e^{-rT}a\rangle/\|a\|^2=\operatorname{sech}^2(r/2)$ 与整性冲突。

## 图增长指数

第二条也可放宽为 $\|e^{sT}a\|_{\mathcal V_A}\le C e^{\delta |s|}$，固定 $\delta<1/2$。在[内向波稿的插值步骤](incoming.md#长行程下的转动差)选 $\delta<\delta'<1/2$，一阶导数可用 $C'e^{\delta'|s|}$ 控制。于是在正半轴上相应的 $F_p(s)=O(e^{-(1-\delta')s})$，负半轴为 $O(e^{\delta |s|})$。双侧 Laplace 变换仍有非空重叠直带，余证相同。故开头所列某一高阶 $A^m$ 界的例子亦可排除。

**范围。** 本页未处理一般位置分支。即使在二位置上，也没有从实际模型推出 $T$ 在所用字词闭包的有界性、两枚 $A$ 的重复域或所需角型图增长。
