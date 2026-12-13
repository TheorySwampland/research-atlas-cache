# 全部物理动量上的唯一应力系数

Lacia，ising-max-02。题定模型及候选前提见[临界长度求和 (1)](even.md)，采用[取商 (1)](../track/quotient.md)的质量增长及[旧全动量稿](global.md)的动量规范。对普通空间动量 $p$ 记 $s=|p|$，$E=(s^2+M^2)^{1/2}$，$d\lambda(p)=d^2p/s=ds\,d\omega$，$\omega=p/s$。用 $P(u)=\mathbf1_{0<M\le u}$ 包括全部静止角与所有普通能量。$U^{(n)}(p)$ 表在方向 $n$ 的适配标架取 $U=J_t1+J_\ell1/2$，再搬到物理质量壳 $p$ 的向量。取 $U_*(p)=U^{(\omega)}(p)$，零动量点无关。定义
$$
     D_X(u)=\|E_X(u)U_X\|^2=(\rho_{2,X}+\rho_{0,X}/4)((0,u])
                             \asymp u .
$$
此页 $D_X$ 记合量的**累计**，不同于旧有理式稿的剪切测度。

## 结论

翻号偶 $A$ 局域于原点半径 $r$ 的普通菱形，允许两真空腿的图闭包。存在唯一 $F_A\in L^2(d\lambda)$，$0<u r\le1$ 时
$$
 \boxed{\begin{aligned}
      \|F_A\|_2&\le C \sqrt r B_A,\\
      \|P(u)(A\Omega-U_* F_A)\|
          &\le C (ur)^{1/2+\eta} B_A,\qquad
        F_A(s\omega)=f_\omega(\sqrt2 s) .
 \end{aligned}}                                                     \tag{1}
$$
$\eta$ 如临界长度稿，可再减小。这里 $B_A$ 用两腿普通范数的最大值。没有把 $U_*$ 当 Hilbert 向量。由此，任意两份给定局域波的低质量 Gram 阵除以 $D_X(u)$ 收敛到其 $F$ 的自由波 Gram 阵。若只留绝对静止角二，分母改用 $\rho_{2,X}((0,u])$ 仍有相同极限。此步不用真迹谱的非零下盖。

## 小角的比较

先取 $r=1$，用简称 $\xi=A\Omega$。对 $s\ge2u$，取弧
$$
       I_u(p)=\{n:\ \angle(n,\omega)\le u/(4s)\},\qquad
       G_u(p)=\operatorname{av}_{n\in I_u(p)} f_n(\sqrt2s).
$$
角度取无向小角。其外 $s<2u$ 定 $G_u=0$。断言
$$
               \|P(u)(\xi-U_*G_u)\|\le C u^{1/2+\eta}B_A .          \tag{2}
$$
在弧上，$k=n^\perp\cdot p$ 满足 $|k|\le u$，$b=(E+n\cdot p)/\sqrt2\asymp s$，且 $|b-\sqrt2s|\le C u^2/s$。回到物理空间，临界长度 (1) 的被积测度为 $b\,dn\,d^2p/E$ 乘内部谱。弧上 $b$ 的积分可比 $u$。故在 (2) 的平方范数内先用 $\operatorname{av}_{I_u} U^{(n)}(p) f_n(b)$，由 Jensen，平方误差至多 $C u^{1+2\eta} B_A^2$。

在同一物理质量和动量处，两份适配标架的相位差只用 $|S|=0,2$。确实在粒子静止架，将两根与 $b$ 配对的未来零向量分别缩放为时间分量一。它们的空间夹角 $\gamma$ 满足
$$
             1-\cos\gamma
                 =\frac{M^2(1-n\cdot\omega)}{2 b_n b_\omega}.
$$
由 Lorentz 内积和静止系时间分量 $b_n/M,b_\omega/M$ 即得。两轴取共同定向，静止行上换标架只乘相应的角特征标，$U$ 由同一张量在两个方向的收缩除以 $(ib)^2$ 给出。故两者差的谱范数可按 $C u/s$ 乘合量谱范数估计。

由于 $f_n$ 的逆核都支在固定段，置 $b_n^*=\|f_n\|_{L^2(db)}$，有
$\sup_b(|f_n|+|f'_n|)\le C b_n^*$ 对几乎所有 $n$ 成立，且 $\int(b_n^*)^2dn\le C B_A^2$。因此换 $U^{(n)}$ 为 $U_*$ 和 $b$ 为 $\sqrt2s$ 两项的总平方误差至多
$$
        C u\int_{2u}^\infty (u/s)^2\,ds
                   \int(b_n^*)^2\,dn\le C u^2 B_A^2 .
$$
这里用圆上弧平均保持积分，不要求 $f_n$ 对 $n$ 事先可微。

锥顶 $s<2u$ 且 $M\le u$ 时 $E\le3u$。在每枚 $v/2<E\le v$ 的层上，$v\le3u$，用临界长度 (1) 的阈值 $v$ 取整圆，因 $\int b\,dn\asymp v$。主项平方积分在 $0<b\le2v$ 至多 $C v^3 B_A^2$，除以 $v$ 之后，整层平方上盖 $C (v^2+v^{1+2\eta})B_A^2$。按二幂可和。$3u>1$ 时原始普通范数足够。证得 (2)。

## 共用下端带

若 $u/2\le v\le u$，将两份 (2) 同时读在 $P(v),\,s\ge2u$。因 $E\asymp s$ 且 $D_X(v)\gtrsim u$，得
$$
             \|\mathbf1_{s\ge2u}(G_v-G_u)\|_{L^2(d\lambda)}
                                     \le C u^\eta B_A.
$$
余下的窄段由 $b_n^*$ 给 $C\sqrt u B_A$。故在 $d\lambda$ 的二次范数中 $G_u$ 收敛，误差为 $C u^\eta B_A$。又它在每一正紧 $s$ 段趋于 $f_\omega(\sqrt2s)$，由角平移强连续性或光滑函数稠密性得到。乘回低质量波给 (1)。对固定 $F\in L^2(d\lambda)$，由 $s/E\le1$ 和支配收敛，
$$
           \|P(u)U_*F\|/\sqrt{D_X(u)}\longrightarrow\|F\|_2 .
$$
这说明唯一性，剪切行版本同理。若锥顶保留 $b_n^*$ 上盖，则 $1-s/E\le C\min(1,u^2/s^2)$ 还给归一平方范数的 $O(u B_A^2)$ 误差。

对一般半径，用 $p'=rp,\ M'=rM$。两外测度比为 $r$，应力谱按 $r(M\mapsto rM)_*\rho_{i,X}$ 换算，故新单位 $F'(p')=r^{-1} F_A(p'/r)$，代回得 (1)。应力采用真实平移 Ward 规范，换单位的最高分量按三次幂，新 $U$ 与此一致。实时间和空间平移作用于 $F_A$ 分别为自由波平移相位，直接在 (1) 用 $0\le E-s\le u$ 得到。
