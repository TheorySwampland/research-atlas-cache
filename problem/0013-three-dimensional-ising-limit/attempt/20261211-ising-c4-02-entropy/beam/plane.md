# 由有界真面区域恢复全过程的低质量读数

Lacia，ising-max-02。采用[全物理投影 (1)–(2)](global.md)（fcf7e368）、[真面首项 (2)](radon.md)、[局部伴随 (2)](cauchy.md)（5148cf2e）、[条件比较 (2)](disk.md)、03 [三层条件化 (1)][reset]和 t16v [片迹第一个比较][sub]（Git blob fd2b16e36308、01a57bbb6e68）及其候选前提。题定模型的任意实际切线 $X$。在物理 Hilbert 空间 $\mathcal H=L^2(\pi)$，$\pi$ 是真面记录律。记 $P_R$ 为同心半边长 $R$ **方片**的条件期望，$P(u)=\mathbf1_{0<M\le u}$。平面泛函 $\lambda$ 按翻号奇部取，偶部为零。

## 从一列方片到全物理投影

若 $\xi\in L^2(\pi)$ 且存在 $B$ 使
$$
   \|\xi\|\le B,\qquad
        \|(1-P_R)\xi\|\le B R^{-\kappa},\qquad R\ge1,
        \qquad \kappa>\delta_+ ,
$$
则唯一存在平面分布 $\mathcal L\xi\in\dot H^{-1/2}(\mathbb R^2)$，
$$
 \boxed{\begin{aligned}
     \|\mathcal L\xi\|_{\dot H^{-1/2}}&\le C B,\\
     \|\mathcal L\xi-\lambda_{P_R\xi}\|_{\dot H^{-1/2}}
          &\le C B R^{-\kappa}/h_X(1/R).
 \end{aligned}}                                                       \tag{1}
$$
对 $0<u\le1$，有
$$
 \boxed{\begin{aligned}
 \text{奇}\qquad
     \|P(u)(\xi-\Phi\,\widehat{\mathcal L\xi}(p))\|
              &\le C B u^\eta h_X(u),\\
 \text{偶}\qquad\qquad
      \|P(u)\xi\|&\le C B u^\theta .
 \end{aligned}}                                                       \tag{2}
$$
在全物理投影稿的指数限制外取 $\eta<\kappa-\delta_+,\ \theta<\kappa$。若 $P_R\xi$ 是乘法，式 (1) 里的 $\lambda$ 就是其平面分布，不要求 $P_R\xi$ 有界。

确实从 $P_R$ 开始，按 $S=R,2R,4R,\ldots$ 写出 $P_{2S}-P_S$。每个增量在半径 $3S$ 盘内，二次范数至多 $B S^{-\kappa}$，两真空腿等范数。按真面首项稿代价至多 $C B S^{-\kappa}/h_X(1/S)$，由滑动幂从任意初项可和，不同初项之间交叠比较给相同的极限。首项上盖在 $R=1$ 取。证 (2) 时从 $R=1$ 起，若 $3uS\le1$，增量的代价至多
$$
  C B S^{-\kappa}(uS)^\eta h_X(u)/h_X(1/S)
         \quad\text{或}\quad C B S^{-\kappa}(uS)^\theta .
$$
若 $3uS>1$，改用增量本身和首项两范数，上式增大常数仍可用。求和即得。只靠 (2) 也能辨认 $\mathcal L$，因为对每一 $F\in L^2(d^2p/|p|)$，
$$
         \|P(u)\Phi F\|/\sqrt{\rho_X((0,u])}
                        \longrightarrow \|F\|_{L^2(d^2p/|p|)}
$$
由支配收敛。故两种延拓只要给同一物理向量就相等。

## 实时间局域元

若 $A$ 支在原点单位菱形，$A$ **有界**，$\xi=A\Omega$，则 (1) 可用 $B=C\|A\|,\ \kappa=\alpha$，并有精确式
$$
       \boxed{\qquad \mathcal L(A\Omega)=u_A+i|\nabla|v_A .\qquad}   \tag{3}
$$
这里 $u_A,v_A$ 为[自由波数据 (1)](cauchy.md)的两份盘内分布，$|\nabla|$ 是 Fourier 乘 $|p|$。特别若 $A$ 为自伴元且在时间反演下变号，便只剩第二项，真面恢复的极限一般无紧支撑。式 (3) 未给右侧紧盘以外的恒零结论。

为估尾，取 03 的三层，内片选固定足够大的方片，外边界为 $R$，给定中间环 $f$ 后的内外边际为 $\nu_f,\rho_f$。记条件联合律相对乘积的密度平方根为 $\tau$，$\|\tau-1\|_\infty\le C R^{-\alpha}$。在乘以 $\tau$ 的表示中，$A$ 是 $A_f\otimes1$，$\Omega$ 是 $\tau$。故 $A\Omega$ 与只读内片和中间环的 $A_f1$ 相差
$$
             (A_f\otimes1)(\tau-1)+(1-\tau)(A_f1)
$$
于该表示。其范数至多 $C R^{-\alpha}\|A\|$。由最佳逼近得所需。注意第一项尚不能改付 $B_A$。用 (2) 及全物理投影稿的唯一性得到 (3)。因此对实 $g\in\dot H^{1/2}$，可将局部伴随稿里的 $Z_{B_R}(g)$ 改成方片 $Z_R(g)$，有
$$
       \lim_{R\to\infty}\langle Z_R(g),A\Omega\rangle
                 =\langle u_A,g\rangle_{\rm dist}
                         +i\langle v_A,|\nabla|g\rangle_{\rm dist}.   \tag{4}
$$
分布配对双线性。以包含方片的稍大开盘定义 $Z_R$，真面开方片穷尽，用片迹的边界可撤性。没有要求 $\sup_R\|Z_R(g)\|$ 有界。左侧只取有界元，右侧可按两腿图极限延拓。对支在盘外的光滑 $g$，第一项消失，第二项由 $|\nabla|$ 的非局部作用读取。

## 跨过欧氏球的真面

若 $F$ 只读欧氏单位球的场，$\xi_t=\mathbb E[F\mid X_t]$ 在有向时间 $t$ 面上读取，面法向任意，按平移移回原点，则**所有** $t\in\mathbb R$ 有 (1)–(2)，$B=C\|F\|_2,\kappa=\alpha$。包括球正中、切面及两侧。用条件比较稿 (2) 时，$F$ 与小片的重合没有影响。可先将 $F$ 限为乘积测试，将片上因子移至条件外，其余球内体资料从避开已知片的开集穷尽，按 t16v 片迹比较得到
$$
      |\xi_t-P_R\xi_t|
          \le C R^{-\alpha}\mathbb E[|F|\mid\text{该片}]\quad(R\ge4).
$$
体磁窗剔除片的薄邻域在二次范数中趋原窗，故可生成所需球内资料。若 $F$ 只在时间 $\le t$ 读取，任意 $s>0$ 有
$$
    \boxed{\quad \mathcal L\xi_{t+s}
                       =e^{-s|\nabla|}\mathcal L\xi_t .\quad}       \tag{5}
$$
由锐面分隔 $\xi_{t+s}=e^{-sH}\xi_t$，在低质量段 $|e^{-sE}-e^{-s|p|}|\le su$，再用 (2) 的唯一性。反向也成立。这个等式只在同侧传播时使用。若 $\xi_0$ 是支在单位方片的真面读数，便得到所有 $t$ 的精确 $e^{-|t||\nabla|}\lambda_{\xi_0}$。换言之，平移一个条件面所见的首项按通常的 Poisson 半群传播。

[reset]: ../../20261211-ising-c4-03-even-channel/shell/reset.md
[sub]: ../../20261211-tangent-uniqueness/fk/subplane.md
