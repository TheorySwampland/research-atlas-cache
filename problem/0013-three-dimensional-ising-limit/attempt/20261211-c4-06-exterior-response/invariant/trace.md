# 二阶长度波在剪切列上的双倍谱隙

Lacia，ising-06，v1，2026-12-12 UTC。取[指数位置尾 (1)–(4)](gap.md)的单条切线和候选上游。第一节另用 02 [标量接触 (4) 的逐条配对](../../20261211-ising-c4-02-entropy/balance/mixed.md#以零动量边界值作输出)。最后一节用该端[有限传播](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)。仍记指数尾参数为 $m_*>0$，$D$ 为单份无迹剪切平方谱，$Z$ 是正长度上的真实接触波。

## 谱公式

令 $\alpha$ 为实有号测度
$$
                d\alpha(M)=\overline{(J_t^*\kappa Z)(M)}\,dD(M).
$$
实性由楔实结构给出，横反射又给 $J_w^*\kappa Z=0$。则
$$
 \boxed{\quad
        \alpha|_{(0,2m_*)}=0,\qquad
        \frac{2 B_X(q)}{q^2}=
              \int_{[2m_*,\infty)}
                       \frac{M^2}{q^2+M^2}\,d\alpha(M)
                                  \qquad(q\in\mathbb R^\times).
       \quad}                                                       \tag{1}
$$
这是 $\kappa Z$ 在一份剪切列上的支撑结果。它比[谱隙稿 (2)](gap.md)中 $N_q$ 对同列的正交区间长一倍，不表示所有 $N_q$ 的谱隙也已增大。

由 (1) 的指数尾前件，$c_2=\int x^2\,d\zeta$ 有限，$\kappa Z$ 存在。还可用 $N_q/q^2\to\kappa Z/2$ 在质量型域的收敛。普通范数由 $|\nu(q)|/q^2\le\kappa/2$ 得出。对质量范数，变分的空间导数 $-i e^{iqx}/q$ 扣去原点常数后为 $-i(e^{iqx}-1)/q$，其模至多 $|x|$，在 $L^2(\zeta)$ 趋于 $x$。将单条调和质量型用于两份非零实参数之差，再按闭性取极限，因条件均值零，
$$
                  \|M\kappa Z\|^2=4 c_2 .                           \tag{2}
$$
由 $D([0,L])\le C L$，$D$ 在 $(0,1]$ 有限，且 $\int_1^\infty M^{-2}dD<\infty$。对两段分别用 Cauchy 及 (2)，得到 $|\alpha|$ 有限。

标量接触给
$$
       \frac{2B_X(q)}{q^2}=\langle \kappa Z,Z_q\rangle
             =c_2-\int_0^\infty \frac{q^2}{q^2+M^2}d\alpha(M).
$$
第一项是 $\|\sqrt\kappa Z\|^2$。左边在 $q\to\infty$ 时趋零，按 $2(1-\cos(qx))/q^2\le x^2$ 即可。故 $\int d\alpha=c_2$，得到 (1) 的积分式，暂时在整个正轴积分。

左边由指数尾全纯到 $|\Im q|<2m_*$，因为用的是标量余弦积分，按二阶零点补 $q=0$。在 $\Re q\ne0$ 的条带两侧，积分式全纯且与左边一致。在 $q=-it,\ 0<t<2m_*$ 的内紧段上取两侧之差。由
$$
         \frac{M^2}{q^2+M^2}
               =\frac{iM}2\left(\frac1{q+iM}-\frac1{q-iM}\right),
$$
对该段的 $\psi\in C_c^\infty$，按[谱隙稿 (6)](gap.md#输入的跳跃) 取跳跃即为 $\int iM\psi(M)d\alpha(M)/2$。只须在稍大紧段上用 Poisson 核，其余部分在所测段附近全纯。左边无跳跃，给出支撑断言。相同论证在全部正轴逐段说明积分式唯一确定 $\alpha$。

## 指数间距的高带

若有[单条指数间距 (2)](alternative.md)，写 $m=m_X,\ A=A_X$。则
$$
    \boxed{\quad d\alpha(M)
           =\frac{2 A}{m}\mathbf1_{\{M\ge2m\}}\frac{dM}{M^3} .\quad} \tag{3}
$$
确实把该测度代入 (1)，右侧为 $A\log(1+q^2/(4m^2))/(m q^2)$，与[间距读数 (6)](alternative.md#指数间距的精确读数) 相同，故由唯一性得 (3)。因而在每个 $2m\le a<b<\infty$ 上有
$$
      \int_{[a,b]} dD
             \ge 4 A m\big(1/a-1/b\big)^2 .
$$
具体地，$\int_a^b M\,d\alpha=(2A/m)(1/a-1/b)$，由 (2) 及 $4c_2=A/m^3$ 用 Cauchy 即得。又因 $\alpha\ll D$，在 $M>2m$ 的全开轴，$D$ 的绝对连续密度几乎处处严格正，可能另有奇异部分。

## 零动量反射

更一般地，只假设 $c_2<\infty$ 和 $\kappa Z\in\mathcal K$，不要求指数尾。令 $\mathscr R_0=(-1)^j\mathfrak r$，有
$$
              \boxed{\qquad \mathscr R_0\kappa Z=\kappa Z .\qquad}   \tag{4}
$$
因此 $\kappa Z$ 只在偶整数静止自旋。由完整换轴，
$$
       \mathscr R(q)N_q/q^2
           =\tfrac12\kappa Z_q+
                    (M^2+q^2)^{-1}(v_q-2q v'_q) .
$$
左端在普通范数趋于 $\mathscr R_0\kappa Z/2$，用共同谱强收敛及普通极限。取 $\psi\in\operatorname{Dom}M^2$，并要求 $\psi,M^2\psi$ 都有有界长度支撑。将上式与 $M^2\psi$ 配对，右端第一项极限是 $\langle M^2\psi,\kappa Z\rangle/2$，因 $Z_q-Z=-v_q$ 于正长度，且 $\|v_q\|=O(\sqrt{|q|})$。第二项趋零，因为 $M^2(M^2+q^2)^{-1}$ 为压缩，且 $\|qv'_q\|=O(\sqrt{|q|})$，由质量有理分式得出。

上述 $\psi$ 在 $\operatorname{Dom}M^2$ 的算子图中稠密。先取时间上紧支偶光滑的波核卷积 $\int f(t)\cos(t M)dt$，它有从底空间到算子图的界。对有界长度支撑的普通输入，卷积及施加 $M^2$ 后仍有有界长度支撑，分别用有限传播和 $-f''$ 代 $f$。对任意图向量先用缩到零点的这类概率窗恢复，再对每个固定窗将输入在底空间以有界长度支撑向量逼近即可。因 $M>0$，$M^2$ 的像稠密，证得 (4)。横反射保持 $\kappa Z$，给最后的偶性。这是 [08 一般换轴稿 (5)](../../20261211-ising-c4-08-even-spectrum/residue/phase.md#固定主项的自旋) 在单条有限长度矩下直接用于真正向量的版本。

**范围。** 这里的正谱读数仅针对 (3) 的间距输入。对一般切线 $\alpha$ 暂无整体正号，且 (1) 没有给出 $D$ 在高端的严格增长。此处未证 C。
