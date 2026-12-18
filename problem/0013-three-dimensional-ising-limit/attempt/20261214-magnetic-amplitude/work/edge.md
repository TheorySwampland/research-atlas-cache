# 临界原格的差分观测有纯三次磁化率常数

本页回到题定三维最近邻原格。取[逐圈修正](repair.md)的候选输入，另用 04 的[有无真外端的格边替换 (1)][swap]、[全格比较 (1)–(5)][all]和[白报告的完整壳][shell]。不以原格磁场有纯幂振幅为前提。

## 直接在原格上定义的量

每条正向最近邻格边独立观测
$$
      U_{x,i}=\sigma_x-\sigma_{x+e_i}+u^{-1/2}W_{x,i},
      \qquad B_u(z)=E\operatorname{Cov}(\sigma_0,\sigma_z\mid U),
      \qquad \chi_{\nabla}(u)=\sum_{z\in\mathbb Z^3}B_u(z).
$$
$W$ 是独立标准正态。$B_u(z)\ge0$，因为有限组报告只是在相应键上增加 $u$ 并加实场，条件 FKG 后取鞅极限。记 $I_3>0$ 为[三条格边平方和 (4)][edge]，即各三条差的远端磁荷平方按平移固定第一条边后求和再除以六。

**结论。** 沿用[全格距唯一性的候选证明][C]，令 $X$ 为任一磁单位下的非零固定端，记
$$
     b_*=\int_{\mathbb R^3} E\operatorname{Cov}
              (X(0),X(z)\mid X+W^{\rm cont})\,d^3z ,
$$
其中 $W^{\rm cont}$ 为独立标准白噪声，核按[普通报告谱 (2)][trace]读出。则
$$
         \boxed{\displaystyle
             \chi_{\nabla}(u)<\infty\quad(u>0),\qquad
             \lim_{u\downarrow0}u^3\chi_{\nabla}(u)
                               =\frac{b_*}{I_3}\in(0,\infty).}      \tag{1}
$$
同一个常数用于全格观测自旋加独立格无质量高斯自由场噪声，噪声协方差取格 Green 核的 $1/u$ 倍，见[正交模拟][edge]。这是**给定有噪声格差后**的总量。它可以与未决的零场 $R^\Delta Z_R$ 同时讨论，不能用它替代后者。

## 先给不用唯一性的版本

沿用被引格边稿的磁单位
$$
      A_N^2=E\left(\sum_x e^{-|x|^2/N^2}\sigma_x\right)^2,\qquad
      \ell_N=A_N^2/N^3,\qquad X_N(f)=A_N^{-1}\sum_x f(x/N)\sigma_x .
$$
这里 $A_N$ 仅指标准差。沿 $X_N\Rightarrow X$、$u^3\ell_N\to s\in(0,\infty)$，令
$$
           B_{X,t}^{\,w}= E \operatorname{Cov}(X,X\mid\sqrt t X+W^{\rm cont})
$$
按平移卷积核读。则有有限非负测度的弱收敛
$$
       \boxed{\displaystyle
        \frac1{\ell_N}\sum_z B_u(z)\,\delta_{z/N}
                    \ \Longrightarrow\ B_{X,I_3 s}^{\,w}.}         \tag{2}
$$
先按[全格比较 (1)][all]与极化，固定紧支光滑窗的平均余协方差收敛。原格的卷积测试是
$N^{-3}\sum_x f(x/N)g((x+z)/N)$。对有界 $z/N$，此式对相应积分一致收敛。核的紧集质量有界，因为可选一张固定正窗使该卷积在所需紧集有正常下界。故先有紧支连续测试的收敛，还需排除远处质量。

## 固定一张分割窗

取实非负光滑紧支窗 $f$ 使 $\sum_{j\in\mathbb Z^3} f(x-j)=1$，令 $D_N=X_N(f)-E[X_N(f)\mid U]$。平移网格按 $Nj$。先把估计限制在触及 $Q_{K N}$ 的边上，得误差 $F_N$，其中 $K$ 足够大，固定后再送 $N$。对每个 $m$ 有
$$
      \limsup_N\left(\|F_N-D_N\|_2
                         +\|P_{2KN} F_N\|_2\right)\le C_m K^{-m}. \tag{3}
$$
第一项的平方是多给远报告的预测增益。再给 $Q_{KN}$ 外全部真自旋只会增大这份增益，外报告在给出真外部后可以独立模拟。第二项也受同一增益的平方根控制，先给内部报告及真外端，应用条件收缩。对有无真外端两版用[格边替换 (1)][swap]，上极限的费用只剩逐站白报告增加外记录的增益。由于 $u^3\ell_N$ 趋于正常数，固定目标到外端有宽度与 $KN$ 同阶的完整白报告壳；用[任意幂屏蔽 (3)][shell]及[全格稿撤外端][all]，该增益按任意 $K$ 负幂下降。具体取内壳尺度 $r\asymp_s N$，$K$ 足够大，固定磁窗四次矩一致有界。这里 (3) 先取 $N$ 上极限，不需要格边替换有任何收敛速率。

在 $r=2KN$ 使用[逐圈修正 (1)–(2)](repair.md)，$b$ 取四。因 $\mathcal C_N\asymp\ell_N$ 及严格滑动幂，$K$ 足够大即可满足小量条件。得到误差 $F_N^*$，用原报告及新增的独立随机化估计，对每个固定大 $m$，
$$
 \begin{aligned}
    \limsup_N\|F_N^*-D_N\|_2
       &\le C_m K^{-m},\\
    \limsup_N\sum_{|j|_\infty>8K}
          |E[F_N^*\tau_{Nj}F_N^*]|
       &\le C_m K^{3-m}.
 \end{aligned}                                                       \tag{4}
$$
所有误差的二次范数有统一上盖。重要的是修正使远处协方差可和，并非假定原最优预测已经局部化。

## 送到总和

令 $\Lambda_J=\{1,\ldots,J\}^3$。最优预测的方差不大于同时用修正估计所得的方差，所以
$$
     \frac1{|\Lambda_J|} E\left(\sum_{j\in\Lambda_J}
                                     \tau_{Nj}D_N\right)^2
      \le\frac1{|\Lambda_J|} E\left(\sum_{j\in\Lambda_J}
                                     \tau_{Nj}F_N^*\right)^2 .
$$
对每个充分大的固定 $N$ 先令 $J\to\infty$。左侧因原格剩余核和窗口均非负，极限是
$$
      \sum_j E[D_N\tau_{Nj}D_N]
        =\frac{\sum_x f(x/N)}{A_N^2}\sum_z B_u(z)
        =\frac{\chi_\nabla(u)}{\ell_N}.
$$
这里 $N$ 取整数，$\sum_x f(x/N)=N^3$ 由按模 $N$ 分组得出。右侧是修正后可和协方差的全和。其 $|j|_\infty\le8K$ 部分可用 (4) 换回 $D_N$，代价的上极限 $O_m(K^{3-m})$；其余项的和已有同样上盖。对固定 $K$ 再送 $N$，每一项都按[全格比较 (1)][all]收敛至白报告下的对应协方差。最后令 $K\to\infty$，分割窗在连续空间相加，给出总质量上极限 $\int B_{X,I_3s}^{\,w}$。下极限由紧支测试及位置非负。证明了 (2)。

对固定 $u>0$ 的有限性，可直接在[逐圈修正](repair.md)中把 $\sigma_0$ 作为初误差，选足够大初始半径并在**每个格站**平移。所得误差协方差绝对可和，上述大盒比较同样给 $\chi_\nabla(u)<\infty$。$u>1$ 时还可先加噪降到一。

## 用唯一性去掉选列

对任意小 $u$，取首个 $\ell_N\ge u^{-3}$ 的正整数 $N$。由 $\ell_N\asymp\mathcal C_N\to\infty$ 及 $\ell_{N+1}/\ell_N\to1$ 得 $u^3\ell_N\to1$。相邻比也可直接对高斯权求导，$N$ 倍的权导数由固定倍宽的高斯窗控制，其方差范数与 $A_N$ 可比。由 C 所选 $X$ 唯一。在固定端按白噪的等距换元有
$$
              \int B_{X,t}^{\,w}=b_*/t .
$$
这个 $b_*$ 在 $X$ 乘正常数时保持不变，且由[普通谱下盖][trace]和完整壳估计严格正有限。将 (2) 乘 $u^3\ell_N$ 即得 (1)。此处没有将 $\ell_N$ 换为某个确定纯幂，只用它选取中间尺度。

[edge]: ../../20261211-scale-information/edge.md
[swap]: ../../20261211-scale-information/screen/swap.md
[all]: ../../20261211-scale-information/posterior.md
[shell]: ../../20261211-tangent-uniqueness/box/mismatch.md
[C]: ../../20261214-absolute-magnetization/work/result.md
[trace]: ../../20261211-c4-06-exterior-response/filter/trace.md
