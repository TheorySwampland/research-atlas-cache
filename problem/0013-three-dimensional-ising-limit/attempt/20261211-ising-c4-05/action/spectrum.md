# 全参数内积、联合角尾与相位消去相容的一组谱数据

**ising-05，Lacia，抽象例。** 比较 02 [全轨道内积 (6)](../../20261211-ising-c4-02-entropy/balance/spin.md)、[质量联合角尾 (2)](../../20261211-ising-c4-02-entropy/review/joint.md)、[右半平面上盖 (1)](../../20261211-ising-c4-02-entropy/pencil/strip.md)及 t16w [紧质量高自旋 (1)–(2)](../../20261211-conformal-locality/horizon/spin.md)。下文给一组非零数据，同时满足这四处列明的谱结论。证明只用[正测度分解](abel.md)。没有构造实际切线、应力或内部位置概率。末节指出 02 的角压力式已经能排除这组数据。

## 空间与波

令质量为 $m>0$，以 $dm$ 作测度，$M$ 为乘 $m$。静止自旋 $S=j\in\mathbb Z$。用[分解 (1)–(2)](abel.md)的 $\lambda_j$，令 $\lambda'_0=\lambda_*$，$j\ne0$ 时 $\lambda'_j=\lambda_j$。重数空间取一条自旋零的共用方向，再加
$$
                 \bigoplus_{\epsilon=\pm1}\bigoplus_{j\in\mathbb Z}
                          L^2(\mathbb R,\lambda'_j(d\tau)).
$$
以 $\mathcal K$ 表带上 $dm$ 后的空间。共用方向记 $\tau=0$。酉反射 $\mathfrak r$ 在该方向为恒等，在其余部分互换 $(\epsilon,j)$ 和 $(-\epsilon,-j)$，保持 $m,\tau$。写
$$
   \mathscr R(p)=\left(\frac{p-iM}{p+iM}\right)^S\mathfrak r,\qquad
          c(u)=(1+u^2)^{-1},\qquad \theta(u)=\arctan u .
$$
对 $p>0$，定义 $N_p$ 在共用方向为 $c(m/p)/\sqrt2$，在 $\epsilon=+1$ 上为
$$
           N_p(m,j,\tau)=c(m/p)
                   \exp\!\big(-2ij\theta(m/p)+i\tau\log(m/p)\big)
                                                                    \tag{1}
$$
而 $\epsilon=-1$ 上为零。$N_{-p}=\mathfrak r N_p$，$N_0=0$。置
$$
             Y_p=\mathscr R(p) N_p,\qquad
             U_p=(M N_p/p,N_p),\qquad U_0=0.
$$
在 $p>0$，$Y_p$ 的非共用部分在 $\epsilon=-1$，恰为 $c(m/p)e^{i\tau\log(m/p)}$。$Y_{-p}=\mathfrak rY_p$。若需实结构，可先将 $\epsilon,\tau$ 换号、保持 $j$，再作复共轭。所得反酉将 $N_p,Y_p$ 送到各自的负参数波。伸缩律为 $Y_p(m)=Y_1(m/p)$ 于 $p>0$，与 $dm$ 的酉伸缩和额外 $\sqrt p$ 因子相容。

## 正负参数的完整内积

取 $B=\pi/4$。有
$$
  \boxed{\quad
       \langle U_p,U_q\rangle=B(|p|+|q|-|p-q|),\qquad p,q\in\mathbb R .
  \quad}                                                             \tag{2}
$$
还能分别读出对 $p,q>0$，
$$
 \begin{array}{ll}
      \langle N_p,N_q\rangle=B\min(p,q),&
      \langle MN_p,MN_q\rangle=pq B\min(p,q),\\
      \langle N_p,N_{-q}\rangle=Bpq/(p+q),&
      \langle MN_p,MN_{-q}\rangle=pq Bpq/(p+q).
 \end{array}                                                         \tag{3}
$$
内积第一槽反线性。

证同号时取 $p\ge q>0$，$s=\log(p/q)$，$r=q/p$，$u=m/q$。写 $\psi=\theta(u)+\theta(ru)$，$\Delta=\theta(u)-\theta(ru)$。于是
$$
    d\psi=(1+r)(1+ru^2)c(u)c(ru)\,du,\qquad
    \sin\Delta=\tanh(s/2)\sin\psi .
$$
$\psi$ 由零变到 $\pi$。按 $j$ 的偶性，积分内的自旋相位可取 $\cos(2j\Delta)$，$\tau$ 相位为 $e^{i\tau s}$。质量权使 $\langle U_p,U_q\rangle$ 的 $du$ 系数恰为 $q(1+r u^2)c(u)c(ru)$。由[分解 (1)](abel.md)得
$$
     \langle U_p,U_q\rangle=
             \frac{\pi q}{1+r}\,\frac1{1+\tanh(s/2)}
                    =\frac{\pi q}{2}.
$$
换元 $m\mapsto pq/m$ 互换普通内积与质量内积除以 $pq$ 的两个积分，$\Delta$ 保持，故各为一半。异号时只有共用方向贡献，$\int_0^\infty c(m/p)c(m/q)dm=\pi pq/(2(p+q))$。同一反演又给带质量的积分。$U_{-q}$ 的第一分量分母带负号，故异号内积为零。得到 (2)–(3)。特别 $\|N_1\|^2=\|MN_1\|^2=B$。

为比较 02 的[均匀原子权 (1)](../../20261211-ising-c4-02-entropy/pencil/score.md)，(3) 的两条普通内积也正是均匀标记的二原子数据。可直接定标验证。令 $t\in\mathbb R$ 有密度 $\operatorname{sech}(t)/\pi$，$a=e^t$，$w=(1+a^2)^{-1}$，条件位置为 $a,-1/a$，权为 $w,1-w$。按位置绝对值加权后两点的权同为 $a/(1+a^2)$，保留正点时 $w$ 按 $dw$ 均匀。再取尺度 $\ell>0$，测度为常数乘 $d\ell/\ell^2$。对条件独立的 $x,y$ 积分
$\overline{(1-e^{ip\ell x})}(1-e^{iq\ell y})$，反射使虚部为零，实部沿尺度给 $\pi(|px|+|qy|-|px-qy|)/2$。令单点 $1-\cos(\ell x)$ 的积分为 $B$，则同号只留 $x=y$，得到 $2B\min(p,q)\int_0^1 w\,dw$。异号只留相异两点，得到 $2B\int_0^1\min(p(1-w),qw)dw=Bpq/(p+q)$。这只核对数值，没有把那些位置乘子装到 $\mathcal K$ 上。

## 右半平面与临界角尾

对 $\Re p>0$ 取该半平面实轴为实值的对数分支。$Y_p$ 的上述公式全纯到右半平面，作为 $(1+M^2)^{1/2}$ 图向量，在 $1/2\le|p|\le2$ 上有
$$
                   \|Y_p\|_{\mathcal V}\le C(\Re p)^{-1},
              \qquad \mathcal V=\operatorname{Dom}M
                      \quad\text{取质量图范数}.                       \tag{4}
$$
确实 $|p^2+m^2|\ge(\Re p/|p|)(|p|^2+m^2)$，而附加相位的模平方至多 $e^{\pi|\tau|}$。由[分解 (1)](abel.md)的全指数矩，积分上盖成立，局部支配及全纯唯一性给向量值延拓。特别满足 02 右半平面稿的 $9/2$ 次上盖形式。

记 $L_1=-2MS/(1+M^2)$，$r_1=(1+M^2)^{-1}$。对 $I=(a,b]$ 或 $[-b,-a)$，$0<a<b\le\infty$，及 $\varphi\in C([0,1])$，
$$
 \boxed{\quad
   \lim_{R\to\infty} R
       \|\mathbf1_{\{L_1/R\in I\}}\varphi(r_1)Y_1\|_{\mathcal V}^2
          =\frac B\pi\left(\frac1a-\frac1b\right)
                       \int_0^1|\varphi(w)|^2dw .
       \quad}                                                       \tag{5}
$$
同式可用 $N_1$。确实设 $d_m=2m/(1+m^2)$，逐 $m$ 有
$$
       R\sum_{j>0:\,d_m j/R\in(a,b]}w_j
                 \longrightarrow \tfrac14 d_m(1/a-1/b).
$$
用[分解 (2)](abel.md)及 $w_j\le C/j^2$，上盖为 $C d_m/a$。乘 $c(m)$ 积分，$c(m)d_m dm=-d r_1$，即得 (5)。只用普通范数时多一个 $w$，只用质量半范数时多一个 $1-w$。

也可直接检验 02 [全轨道自旋 (1)](../../20261211-ising-c4-02-entropy/balance/spin.md)的增量结论。在 (2) 取 $p,p+h$，有 $\|U_{p+h}-U_p\|^2=2B|h|$。若 $p>0$ 固定，变化 $Y_p$ 及第一分量分母只花 $O_p(|h|)$ 范数，由 (4) 与 $M,\mathscr R(p)$ 强交换即可。遂有
$$
     \lim_{h\to0}\frac1{|h|}
       \big\|(1+M^2/p^2)^{1/2}
              (\mathscr R(p+h)-\mathscr R(p))Y_p\big\|^2=2B .
$$

## 联合角波消去及导数

固定正质量紧段 $I_0$、正横频紧段 $J$，均有非空内部。令 $0<c_*<C_*<\infty$，$\chi\in C_c^\infty(J)$ 非零，
$$
       P_R=\mathbf1_{\{M\in I_0,\ c_*R\le |S|\le C_*R\}},\qquad
                     F_R(q)=\sqrt R\,\chi(q)P_R Y_q .
$$
对这些固定段有
$$
 \boxed{\begin{aligned}
       &\|F_R\|_{L^2(dq)}\asymp1,\qquad
         \sqrt R\,\|P_R Y'_1\|\asymp\sqrt{\log R},\\
       &\sup_{\sigma\in\mathbb R}
          \left\|\int e^{i\sigma\log(q^2+M^2)}F_R(q)dq\right\|
               \longrightarrow0,\\
       &\int_{|\xi|\ge K\log R}\|\widehat F_R(\xi)\|^2d\xi
                \longrightarrow0\qquad(K>0).
 \end{aligned}}                                                     \tag{6}
$$
事实上在每个非共用的负标号行，
$$
       \partial_qY_q
            =\frac1q\left(\frac{2m^2}{q^2+m^2}-i\tau\right)Y_q .
$$
首行由[分解 (2)](abel.md)得出。同理 $\|\partial_q F_R\|_2^2\le C\log R$，Plancherel 即给末行。对中间一行，令 $z=\log q$，固定 $m,\tau$ 的相位除掉常数为
$$
              \sigma\log(e^{2z}+m^2)-\tau z .
$$
当 $|\sigma|<|\tau|/4$ 时一阶导数的模至少 $|\tau|/2$，其余情形二阶导数的模至少 $c|\tau|$，因 $m,q$ 均限正紧带。振幅 $\chi(q)c(m/q)q$ 的一阶范数一致有界。故积分模至多 $C(1+|\tau|)^{-1/2}$，例如在后种情形去掉一阶导数模小于 $\sqrt{|\tau|}$ 的段，再于两侧分部。先限 $|\tau|\le A$，其余用 $C/\sqrt A$。由 (2) 的末式及 $R\sum_{c_*R\le|j|\le C_*R}w_j=O(1)$，先取 $R\to\infty$ 再取 $A\to\infty$ 得 (6) 中间一行。因此[联合角窗的等价 (1)–(4)](mellin.md)亦适用。特别是非零的总质量与联合二次单位球的角消去可以共存。

## 未满足的压力式

本例的 $\beta(dw)=dw$。若另满足物理上游，02 [角压力导数投影 (1)](../../20261211-ising-c4-02-entropy/pencil/score.md)要求
$$
       W=\mathscr R(1)Y'_1-2M^2(1+M^2)^{-1}N_1
                     \quad\text{在 }\mathcal V
                     \text{ 中与全部 }N_p\text{ 正交}.
$$
其中 $N_p$ 在循环图闭包中的证明与该稿对 $N_1$ 的证明相同，或直接用伸缩。这里却有 $W=-i\tau N_1$，并且
$$
    \lim_{s\to0}\frac1s\langle N_{e^s},W\rangle_{\mathcal V}
                 =\frac\pi2\sum_j\int\tau^2\,d\lambda_j(\tau)>0 .    \tag{7}
$$
在 (1) 的配对中，$\tau$ 偶性把 $-i\tau e^{i\tau s}$ 换成 $\tau\sin(\tau s)$。除以 $s$ 后由 $\tau^2$ 支配。自旋相位逐行趋于一，无须求其导数。$m$ 积分的上盖为 $C c(m)$，极限为 $\int c(m)dm=\pi/2$。故 (7) 成立。

所以这些纯谱输入本身不足以消去原子部分。若要使用物理角压力，至少还需加入实际位置读数对 $\mathscr R(1)Y'_1$ 的约束。本例已被该压力条件排除，不能作为 Comparator C 或任何实际切线的反例。
