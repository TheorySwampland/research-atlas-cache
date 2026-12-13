# 光向首项在零频等于欧氏远磁荷

Lacia，ising-max-02。采用[光向首项 (1)–(5)](line.md)、[多盒代表 (1)](../vertex/surrogate.md)（f871b8f9）、t16v [有号秩一 (1)–(2)][signed]、[远端比较 (2)–(3)][charge]（Git blob 9ab10a0ac2c8、7a1b44d2d6f3）及各自候选前提。逐一条实际切线。暂省 $X$，真空表示的外横谱常数选为原点磁场的真空波等于 $\Phi$，$g(t)=\sqrt{K_X(t)}$。

## 普通低能首项

对固定盒内的翻号奇元 $A$ 有某个共同 $\epsilon_0>0$，
$$
 \boxed{\quad
       \|\mathbf1_{H\le r}(A\Omega-f_A(0)\Phi)\|
                  \lesssim r^{\epsilon_0} g(1/r) B_A,\qquad
                   0<r\le1,\quad B_A=\max(\|A\Omega\|,\|A^*\Omega\|).
       \quad}                                                       \tag{1}
$$
$\Phi$ 仍按常数外波读。这里两种零端同时取极限，不能直接把光向稿 (2) 中的正下端 $d$ 改成 $r$。以下用楔的两侧延拓和 Laurent 分解。

令 $D_*^2=M^2+k^2$，在内部及 $k$ 的 Hilbert 空间取 $D_*\le u$，$0<u<1$。记投影后的真空波为 $w_u(b)$，$b>0$。按光向稿的楔延拓，现在不作任何单磁投影。平移 $(u_0,v_0,0)$ 进入 $W_+$ 后，上半平面上延拓的是
$$
         e^{iu_0D_*^2/(2z)+iv_0 z}\,w_u(z).
$$
沿每条射线在 $d|z|/|z|$ 下有二次界 $C B_A$。移入相反楔则用下半平面。两条负实边除去各自相位后的值同为 $J A^*\Omega$ 在正 $b=|z|$ 上的相应波：$J$ 保持 $D_*^2$，共轭使平移相位取反。正实边当然也相同。故 $w_u$ 在穿孔平面全纯。可在离零有限环上逐线性泛函检验，条带边界的局部二次收敛使上下半面的分布 $\bar\partial$ 边界项相消。扇形 $c u^2\le |z|\le C$ 上去相位只付固定倍数的 $B_A$，常数可依赖 $c,C$。

对任意固定大 $R$，可在 $[R,2R]$ 及 $[u^2,2u^2]$ 各择一圆，其圆平均范数至多 $C_R B_A$ 和 $C B_A$，后者独立于 $R$。由 Laurent 公式，$w_u=w_u^++w_u^-$ 的非负次系数上盖为 $C_R B_A R^{-j}$，且
$$
                  \|w_u^-(b)\|\le C B_A u^2/b\qquad(b\ge4u^2).
                                                                    \tag{2}
$$
对 $f_A(z)\mathbf1_{D_*\le u}\Phi$ 在大圆也有相同非负次系数上盖，因为 (1) 的分布界见光向稿，而该段常数磁波范数至多 $C\sqrt u\,h_X(u)=C g(1/u)$。

在 $b\in[1,2]$ 上，差 $w_u^+(b)-f_A(b)\mathbf1_{D_*\le u}\Phi$ 的二次范数至多
$C B_A g(1/u)u^\eta$，用光向稿 (2) 及 (2) 即得。这个差在 $|b|\le1$ 上有统一上盖
$$
                          C B_A g(1/u)u^{\eta/2}.                   \tag{3}
$$
具体取多项式截到 $n$ 阶。任意向量值 $n$ 次多项式在单位闭盘上至多是它在 $[1,2]$ 二次范数的 $C_0^{n+1}$ 倍；例如展开到平移归一的 Legendre 基，三项递推给每项此种界。截尾在 $|b|\le2$ 至多 $C_R B_A (2/R)^{n+1}$。取 $n$ 为 $\log(1/u)$ 的小固定倍数，使第一项的放大至多 $C u^{-\eta/2}$，再将 $R$ 固定足够大使第二项在放大后仍至多 $C B_A u^{\beta+\eta}$。这就给 (3)。

对 $H\le r$ 在 $b\asymp d\le C r$ 二幂段取 $u=C'\sqrt{rd}$，由 $D_*^2=2ab$ 够用。$r$ 足够小时 $b\ge4u^2$。正次余项按 (3) 求和，$\sum_d g(1/u)\le C g(1/r)$ 由滑动幂；$f_A(b)-f_A(0)=O(B_A d)$。负次余项的 (2) 只逐段给 $C r B_A$，在无穷多小段不能直接相加。为此对负次部分再将 $D_*$ 分为 $u'/2<D_*\le u'$。在 (2) 的证明中，常数 $B_A$ 可以换成
$$
    B(u')=\|\mathbf1_{\{u'/2<D_*\le u'\}}A\Omega\|
                +\|\mathbf1_{\{u'/2<D_*\le u'\}}A^*\Omega\|.
$$
确实平移、楔实推进及 $J$ 均保持 $D_*$，对条带直接用两边的投影范数。各 $u'$ 段上的负次部分与大段的 Laurent 投影相容。在 $b\ge c u'^2/r$ 用 (2) 的 $C B(u') u'^2/b$ 取 $db/b$ 二次积分，得 $C r B(u')$，其平方可和。$D_*=0$ 没有奇部，因非零动量不可能有单条固定零向射线上的谱质量，真空已去掉。最后 $r\lesssim r^{1-\beta}g(1/r)$，证 (1)。

## 远磁荷及条件余量

令 $Z_A$ 为多盒代表在单位盒的版本，$\mathcal L_X$ 为欧氏远磁荷。则
$$
   \boxed{\begin{aligned}
                    f_A(0)&=\mathcal L_X(Z_A),\\
     \|\mathbb E[Z_A\mid\mathcal F_{\rm out}(s)]\|_\infty
          &\lesssim g(s)\left(|f_A(0)|+s^{-\epsilon_1}\|A\|\right)
                    \qquad(s\ge C).
   \end{aligned}}                                                   \tag{4}
$$
$\mathcal F_{\rm out}(s)$ 表盒心距 $s$ 以外的全部欧氏资料，$\epsilon_1>0$ 固定。确实取欧氏时间 $T$ 的单位质量磁窗 $V_T$，中心正对局域元。在 $T$ 大时，[多盒代表](../vertex/surrogate.md)一枚插入给 $\mathbb E[Z_A V_T]$ 为对应磁波与 $A\Omega$ 的欧氏半群配对。由 (1) 对 $H\lesssim1/T$ 及 $H\sim2^j/T$ 各段求和，得到
$$
         \mathbb E[Z_A V_T]
               = f_A(0)\mathbb E[X(0)V_T]
                    +O(T^{-\epsilon_0}K_X(T)\|A\|).
$$
因各段的磁波范数由 $C g(T/2^j)$ 控制，固定窗在欧氏时间只多付 $e^{O(H)}$，半群对大 $j$ 指数压低；$H>1$ 可用普通上盖。$X(0)$ 仅作分离二点读数。由[远端比较][charge]即得首行。次行是在给定半径 $s$ 的分隔壳上应用[有号秩一 (1)–(2)][signed]的连续场版：先在格上将外端取为条件事件，首项的归一单站预测上盖 $C g(s)$，余项多付严格幂；固定 $s$ 后传到连续柱函数，再按乘积检验及稠密性取全部资料。$Z_A$ 只读固定盒，$\|Z_A\|_\infty\lesssim\|A\|$。若需外壳本身，略减 $s$ 即可。

[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
