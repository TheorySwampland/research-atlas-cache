# 相反半侧流的弱极限与强平均

Lacia，t16v，2026-12-12。采用[独立纵移的平均](mean.md)的 $\mathcal N,L,R$，以及 t16x [平直楔模群](../../../../20261211-ising-kac-fold/modular/wedge.md)的候选输入。以下是标准 von Neumann 代数上的论证。这里只须 $L,R$ 各自非负、固定真空、有相应半侧包含及同一个模一次权。两者不必对易，也不必先相加为 $b$。

## 结论

写 $\Omega$ 为循环分离真空，$U_s=e^{isK}=\Delta^{-is/(2\pi)}$，$\Delta$ 为 $\mathcal N$ 的模算子。设
$$
      U_s L U_s^*=e^s L,\qquad U_s R U_s^*=e^s R.
$$
对 $t\ge0$、$A\in\mathcal N,\ D\in\mathcal N'$，
$$
         A_t=e^{itL} A e^{-itL}\in\mathcal N,\qquad
         D_t=e^{-itR}D e^{itR}\in\mathcal N' .
$$
$P,Q$ 分别为 $L,R$ 的零点投影。$E(A),F(D)$ 表保持真空态的条件期望，分别到 $\mathcal N\cap\{L\}'$ 和 $\mathcal N'\cap\{R\}'$。则
$$
 \boxed{\begin{aligned}
     A_t D_t&\longrightarrow E(A)F(D)
                         &&\text{弱算子， }t\to\infty,\\
    \frac1T\int_0^T A_tD_t\,dt
        &\longrightarrow E(A)F(D)
                         &&\text{强星， }T\to\infty .
 \end{aligned}}                                                     \tag{1}
$$
这给[平均稿 (1)](mean.md)在双端固定生成元上的另一种证明，并把测试从真空腿扩到普通输入。没有主张单时刻强收敛。

## 模频逃逸

取 $v\in(1-P)\mathcal H$。在 $e^{itL}v$ 下，$K/t$ 的谱测度弱收敛到 $v$ 下的 $L$ 谱测度。确实对实 $r$，
$$
   e^{-itL}U_{r/t}e^{itL}
               =e^{it(e^{r/t}-1)L} U_{r/t}\longrightarrow e^{irL}
$$
强成立，特征函数唯一性及连续性定理即可。负号时极限为 $-L$。特别对每个固定 $M$，
$$
 \begin{aligned}
     \|\mathbf1_{K\le M} e^{itL}(1-P)v_0\|&\to0,\\
     \|\mathbf1_{K\ge-M} e^{-itL}(1-P)v_0\|&\to0
 \end{aligned}                                                      \tag{2}
$$
对任意固定 $v_0$，$R,Q$ 也有同样公式。若有界 $B$ 在实模群下范数连续，对上述移动向量先作用 $B$，两条退带结论仍成立。用紧模频带的卷积在算子范数逼近 $B$ 即可。$P,Q$ 与模群对易。

仅看 $A_t$，真空腿 $e^{itL}A\Omega$ 弱趋 $P A\Omega$。故任一弱算子聚点均在 $\mathcal N$，且由分离性唯一确定。将真空腿固定的论证如[端点稿 (1)](../../../../20261211-ising-c4-07-radial-comparison/chart/factor.md)给出 $E(A)$。它保持真空态、固定代数的双模作用与单位，且正规，正规性也可从忠实正规真空态直接检验单调极限。对 $D_t$ 同理。

对 $\varphi=D_0\Omega,\ \psi=A_0\Omega$，$D_0\in\mathcal N',A_0\in\mathcal N$ 在实模群下范数连续，
$$
    \langle\varphi,A_tD_t\psi\rangle
         =\langle e^{itL}A^*\Omega,\,
                         A_0 D_0^* e^{-itR}D\Omega\rangle .
$$
这只使用两代数互换。按 (2)，非核部分分别去正、负模频无穷，固定的 $A_0D_0^*$ 不能接合。剩下的核部分给 $E(A)F(D)$，稠密性得第一条 (1)。

## 条件期望的一侧强收敛

先设 $A$ 模范数连续。则
$$
        \boxed{\qquad
              E(A_u^* A)\longrightarrow E(A)^* E(A)
                              \quad\text{强算子， }u\to+\infty .
             \qquad}                                               \tag{3}
$$
要留意两个因子的次序。左端在真空上为
$$
            P A^* e^{-iuL} A\Omega.
$$
减去 $P A^*P A\Omega=E(A)^*E(A)\Omega$，其余由 (2) 全部去负模频无穷。另一方面 $E(A_u^* A)$ 的算子范数一致有界，它属于 $\mathcal N$，故 $e^{-\pi K}$ 作用于它的真空腿后范数仍有同一上盖，由 Tomita 公式即得。因此差向量在 $K\le-M$ 的部分范数至多 $2\|A\|^2 e^{-\pi M}$，先送 $u\to\infty$ 再送 $M\to\infty$ 即在真空上强收敛。由 $\mathcal N'$ 循环性得 (3)。同理 $F(D_u^*D)$ 强趋 $F(D)^*F(D)$，此时用 $e^{\pi K}$ 和正模频逃逸。

## 两层平均

记 $B_t=A_tD_t$，$B_\infty=E(A)F(D)$。固定 $S>0$，在时间 $t$ 之后先取宽 $S$ 的平均，再对 $t\in[0,T]$ 平均。这样改变原平均的误差至多 $2S\|A\|\|D\|/T$。由向量 Jensen，不计趋零量，对任意 $\psi$ 得
$$
 \limsup_{T\to\infty}
     \left\|\frac1T\int_0^T B_t\psi\,dt\right\|^2
    \le \frac1{S^2}\int_0^S\!\!\int_0^S
       \langle\psi,E(A_s^* A_r) F(D_s^*D_r)\psi\rangle\,dr\,ds .
$$
这里对每组固定 $s,r$ 应用 (1) 的弱极限，因为
$B_{t+s}^*B_{t+r}$ 正是分别以 $A_s^*A_r,D_s^*D_r$ 作原算子的两份流。$s\ge r$ 时两个期望分别等于 $E(A_{s-r}^* A)$、$F(D_{s-r}^*D)$，由期望的不变性得到。若 $A,D$ 模范数连续，由 (3) 及其对楔版，上式在 $S\to\infty$ 的极限是 $\|B_\infty\psi\|^2$。另一半三角用共轭配对。再用已证弱极限得强收敛。

对一般 $A,D$，用实模群的近似单位磨光，得到共同范数有界的 $A_n,D_n$，分别强星趋于原元。均值中的一项误差由
$$
  \|(A_t-A_{n,t})D_t\psi\|^2
       \le\|D\|^2
          \langle\psi,\operatorname{Ad}e^{itL}
                   ((A-A_n)^*(A-A_n))\psi\rangle
$$
上盖。先对 $t$ 平均并取极限，再由条件期望的正规性送 $n\to\infty$，趋零。另一项同理。对伴随取同一证明，即 (1) 的强星结论。
