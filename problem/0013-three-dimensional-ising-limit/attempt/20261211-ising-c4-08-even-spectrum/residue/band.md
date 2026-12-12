# 任意高质量带的下界与等号

沿用[质量差稿](phase.md)的物理候选输入和记号，$N=N_1$，$d=-u_\ell(1)/2$，$c=\sqrt{\pi/2}\,d$。本页**不假设**该稿的三项等价域条件，不假设 $Cd=0$ 或不变测度总质量有限。只用 02 [逐切线换轴 (3)](../../20261211-ising-c4-02-entropy/balance/vector.md)、[混合界 (1)–(5)](../../20261211-ising-c4-02-entropy/balance/mixed.md)、[正向热核](../../20261211-ising-c4-02-entropy/heat.md)、[有限传播](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)、真长度联络的型公式以及所列上游。尚未证明足够的上界。

## 结论

对每个 $0\le a<b<\infty$，设
$$
    L_{a,b}=\liminf_{R\to\infty}
          \frac1{(b-a)R}\int_{aR}^{bR} s^4\|N(s)\|^2\,ds .
$$
则
$$
  \boxed{\quad
          L_{a,b}\ge\|d\|^2,\qquad
          L_{a,b}=\|d\|^2\ \Longrightarrow\ Cd=0 .
       \quad}                                                       \tag{1}
$$
因此在没有非固定不变概率的分支，每个带都必须有**严格**下界，见[中心配对 (1)](center.md)。反过来，已知 $Cd=0$ 时，若无附加正则性，本页不主张高质量带达到下界。

更精确地，若有一个 $L_{a,b}<\infty$，则存在唯一的质量常向量 $e\in\mathcal W$，使对每枚紧中心、紧真长度的 $\phi\in\operatorname{Dom}\mathsf M^2$ 且 $\mathsf M^2\phi$ 也有紧真长度支撑，
$$
 \begin{aligned}
     \int_0^\infty\langle\phi(s),e\rangle ds
                          &=\tfrac12\langle\mathsf M^2\phi,\lambda c\rangle,\\
     R_0e&=\mathfrak r e=e .
 \end{aligned}                                                       \tag{2}
$$
这里紧真长度允许 $0\le\Lambda\le L$，$R_0=(-1)^S\mathfrak r$。对于全部带，
$$
 \boxed{\quad L_{a,b}\ \ge\ \|e\|^2
       =\|d\|^2+\frac2\pi
              \left\|(1+\mathsf M^2)^{1/2}
                     \big((1+\mathsf M^2)^{-1}e-v_c\big)\right\|^2 .
          \quad}                                                    \tag{3}
$$
末项为零当且仅当 $Cd=0$。$v_c$ 见[标量右逆 (1)](inverse.md)。若取得 (1) 的等号，沿实现该下极限的每列 $R_n$，在 $a<s<b$ 的二次空间内有
$$
              (R_n s)^2 N(R_n s)\longrightarrow e
                 \qquad\text{强收敛}.
$$
比较[质量差稿 (1)–(2)](phase.md)，在那里用一枚二阶差得到 $F_1=e+E_1$，$E_1$ 在全质量轴平方可积。本页只从一个带的有限下极限得出 (2)，不声称这份余项平方可积。

## 先限制质量带

令 $p=R^{-1}>0$，采用
$$
        Y_p=R_pN_p,\qquad F_p=\frac{\mathsf M^2+p^2}{p^2}Y_p,\qquad
        R_p(s)=\left(\frac{p-is}{p+is}\right)^S\mathfrak r .
$$
在质量表示中，$N_p(s)=N_1(s/p)$，$F_p(s)=F_1(s/p)$。换轴算子逐质量酉，故
$$
 \left|
    \|\mathbf1_{(a,b)}F_p\|_2-
       \left(\frac1R\int_{aR}^{bR} s^4\|N_1(s)\|^2ds\right)^{1/2}
 \right|\le\sqrt p\,\|N\| .
$$
若 $L_{a,b}$ 有限，沿下极限序列，$F_p$ 在 $(a,b)$ 有弱收敛子列。关键是要把这个弱极限与正长度方程联系起来。质量截断不保持紧长度支撑，不能直接套用正长度的局部式。

## 质量窗给任意阶长度尾

令 $\phi$ 只需在底空间中，有紧中心支撑且支在 $\Lambda\le L$，取偶光滑紧支窗 $\chi$，记 $\psi=\chi(\mathsf M)\phi$。由余弦时间传播，对任意 $n,j\ge0$，
$$
    \|\mathbf1_{\{\Lambda>L+t\}}\mathsf M^{2j}\psi\|
              \le C_{\chi,n,j}(1+t)^{-n}\|\phi\|\qquad(t>0).
                                                                    \tag{4}
$$
确实将 $s^{2j}\chi(s)$ 作余弦逆变换，传播到该带时仅剩绝对时间至少 $t$ 的迅降积分。中心支撑不变。特别 $\mathsf M^{2j}\psi$ 可与 $\lambda c$ 配对，因为 $\|\mathbf1_{\{\Lambda\le l\}}\lambda c\|^2=l^3\|c\|^2/3$。也可对小参数 $p$ 使用
$$
  \sup_X \big(\|(v_p)_X\|+|p|\|(v'_p)_X\|\big)\le C\sqrt{|p|}.
$$
这是单纤维有理质量系数与剪切谱线性增长的直接上盖。

由逐切线换轴式，可将下式先与有限中心及有界长度的槽配对，再在 $\psi$ 上用 (4) 去掉长度限制，
$$
 \begin{aligned}
  \langle\psi,F_p\rangle
     &=\tfrac12\langle(\mathsf M^2+p^2)\psi,\lambda^2(Z-v_p)\rangle
                         +\langle\psi,v_p-2p v'_p\rangle\\
     &\longrightarrow \tfrac12\langle\mathsf M^2\psi,\lambda c\rangle
                                   \qquad(p\to0).
 \end{aligned}                                                       \tag{5}
$$
严格地说先把 $\mathsf M^2+p^2$ 放在 $\psi$ 一端，右侧 $\lambda^2 Z_p$ 在每个有限中心内二次可积。拆出 $\lambda c$ 后，另一项由 $\|\lambda^2(\mathsf M^2+p^2)\psi\|$ 和上述 $O(\sqrt{|p|})$ 控制。这里使用的是真实质量乘法，没有对长度截断和质量交换次序。负 $p$ 也成立。

未换轴的量同样满足
$$
      \langle\psi,R_pF_p\rangle
          =\langle(\mathsf M^2+p^2)\psi,N_p/p^2\rangle
                    \longrightarrow\tfrac12\langle\mathsf M^2\psi,\lambda c\rangle .
                                                                    \tag{6}
$$
在长度有界带上，$N_p/p^2\to\lambda c/2$ 强收敛。用 $|1-\mu(e^{ipx})|\le p^2\lambda^2/2$ 和 $Z=c/\lambda$，每个高长度二幂段上的范数至多常数乘该段尺度的 $3/2$ 次幂，故由 (4) 可作支配收敛。零长度部分两边均零。

## 识别同一份主项

在给定 $(a,b)$ 中取支离两端的光滑谱窗 $\chi$，在负轴作偶延拓。所有 $\chi(\mathsf M)\phi$ 在该质量段稠密。由 (5)，任一上述弱极限唯一，记为 $u$。在每个 $t>0$ 下，$V_t f(s)=f(s/t)$ 保持测试类，且 $F_{tp}=V_t F_p$。故在 $(a,b)\cap(ta,tb)$ 上 $u=V_t u$。确实沿此前子列在新带 $(ta,tb)$ 上的弱极限为 $V_tu$，而 (5) 在两个带交集给同一结果。取对数变量，局部平移不变的向量值函数为常数，记此常数为 $e$。于是
$$
             (b-a)\|e\|^2\le (b-a)L_{a,b}.
$$
经伸缩，各正质量紧带的测试在 (5) 的极限都由同一个 $e$ 给出。若另一个带的下极限有限，同一计算只能得到这枚 $e$。由 (6) 及 $R_p\to R_0$ 在固定质量带强收敛，$R_0 e=e$。又 $F_{-p}=\mathfrak r F_p$，(5) 的双侧极限给 $\mathfrak r e=e$。当某个带 $L_{a,b}=\|e\|^2$ 时，弱极限唯一且范数收敛，故有强收敛。由 (6) 的酉变换及 $\|N_p\|=O(\sqrt p)$ 即得前述 $N$ 的强收敛式。

## 去掉高低两端

要从正质量紧片回到 (2)，取 $\chi$ 为偶光滑紧支且在零附近恒一，先给测试乘 $\chi(\mathsf M/R)-\chi(\mathsf M/\epsilon)$，其中 $R>1>\epsilon>0$。在质量侧常向量 $e$ 可连续作用在质量一阶图上，去带直接成立。对 (5) 右侧的高质量截断，$\chi(\mathsf M/R)\mathsf M^2\phi$ 在底空间趋于 $\mathsf M^2\phi$。在 $\mathsf M^2\phi$ 的长度上盖之外留一段固定余量，(4) 的尾界换为 $C_n(1+Rt)^{-n}$，故可去掉 $R$。

低质量截断需另算。将 $\mathsf M^2\chi(\mathsf M/\epsilon)$ 写成 $\epsilon^2\chi_2(\mathsf M/\epsilon)$，$\chi_2(s)=s^2\chi(s)$。在 $\Lambda\le L+\epsilon^{-1}$ 上，与 $\lambda c$ 的配对至多
$$
           C_\phi\epsilon^2 (L+\epsilon^{-1})^{3/2}=O_\phi(\epsilon^{1/2}).
$$
在其外按 $\Lambda-L\asymp 2^j/\epsilon$ 分段，(4) 的尾界为 $C_n\epsilon^2(1+2^j)^{-n}$，可将上述小量乘固定常数后求和。因而原点没有漏项，这就给 (2)。此类 $\phi$ 由紧支时间余弦磨光在一阶图稠密，见[质量差稿 (5)](phase.md#固定主项的自旋)。

## 代价与零值

说明[质量差稿的严格代价](phase.md#主项的严格代价)在这里也适用。取紧正长度角图测试 $\psi$，另取在其长度支撑附近恒一的光滑紧支窗 $\eta$。在 (2) 先用有限中心、紧长度的时间磨光测试逼近 $\psi$，磨光半径趋零。由有限传播，$\mathsf M^2\phi$ 同样可限在 $\eta=1$ 处，故
$$
      \langle\psi,e\rangle
           =\tfrac12\langle\mathsf M\psi,\mathsf M(\eta\lambda c)\rangle .
$$
这里 $\eta\lambda c$ 在质量型域，由[循环压缩 (2)](../ward/cyclic.md)。紧支截断不需接触零长度。于是由[中心角方程 (3)](center.md)和 $\lambda$ 的微分可得 $e=(1-2T)c/\lambda$ 在正长度的角图对偶中成立。按质量差稿末节测试 $v_c$ 即得 (3) 与零值判据。由于这一验证只用到了 (2)，同样有 $\int\langle e,N_p(s)\rangle ds=B|p|$。

**边界。** (1) 对任意固定带成立，允许左侧发散。不能从 $\|\mathsf M N\|^2<\infty$ 推出带下极限有限，也没有从 (1) 的必要下界得到相反的上界。
