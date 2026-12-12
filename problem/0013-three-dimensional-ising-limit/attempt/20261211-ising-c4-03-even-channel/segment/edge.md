# 角窗之后的小长度

本端 ising-03，Lacia。取[线段与高自旋配对](contact.md)的全部记号及候选前提，另用 02 本机 `d1fd14a0` 的[质量二重对易子 (1)–(3)](../../20261211-ising-c4-02-entropy/review/internal.md)与 `2a1c32ac` 的[图全纯性 (4)](../../20261211-ising-c4-02-entropy/review/chirp.md#一枚切线上的全纯界)。以下对任意固定一条实际切线成立。各结论为条件推导，未复核整套增广网及其原格前件。

## 结论

取 $b$ 如[配对 (2)](contact.md)，$U_v$ 为在 $T_v$ 上乘两端光滑质量截断得到的向量。低端取 $\chi_1(M/v)$，在 $M/v\ge c_f$ 恒一，在 $M/v\le c_f/2$ 恒零。高端取 $\chi_2(M/v^b)$，在 $M/v^b\le1$ 恒一，在 $M/v^b\ge 2$ 恒零。$c_f$ 取该稿允许的小常数。令 $\omega$ 为支在 $(1,2)$ 内的非负光滑概率密度。记
$$
              \operatorname{av}_R u_v=\int \omega(v/R)u_v\,dv/R .
$$
取任意 $0<\epsilon<1$，置 $\delta=R^{-1+\epsilon}$。固定实光滑截断 $0\le\theta\le 1$，在 $[0,1]$ 恒一，在 $[2,\infty)$ 恒零。则
$$
     \boxed{\quad \mathscr D_f(\eta)
             =-2\operatorname{av}_R
                  \left\langle\theta(\kappa/\delta) U_v,B_\eta(v)\right\rangle
                       +o(1)\|\eta\|_2 .\quad}                     \tag{1}
$$
更精确地，在平均中加入这枚小长度截断的额外误差为 $O_N(R^{-N})\|\eta\|_2$，$N$ 任意。先固定 $f,I,J,\epsilon$。因此若 $\mathscr D_f(\eta)\ne0$，则充分大的 $R$ 上
$$
   \boxed{\quad
       \operatorname{av}_R
          \left\|\mathbf1_{\{\sqrt\kappa\le\sqrt{2\delta}\}} U_v\right\|^2
                    \ \ge\ c_{f,\eta,\epsilon,s}\, R^{-2s/(1-s)} .
           \quad}                                                   \tag{2}
$$
$2\beta-1<s<1/2$。右侧幂的绝对值严格小于二。这里先对 $v^2\kappa Z_v/2$ 作质量和带号自旋的联合谱截断，再作真实长度的截断。没有用到 $\kappa$ 与质量或自旋对易。

## 在双磁波上读二阶矩

设 $\mathcal H_*^s$ 取 t13t [双磁波 (2)](../../20261211-conformal-locality/shellflux/pair.md) 的图范数。对 $0<d\le1$，
$$
  \boxed{\quad
    \theta(\kappa/d)\zeta_\eta(Y)
       =\int\eta(y,z)\,
        \theta\!\left(\frac{(Y-y)(z-Y)}{d}\right)
                         \zeta_{y,z}(Y)\,dy\,dz .\quad}             \tag{3}
$$
内核式按 $\mathcal H_*^{-s}$ 和紧支光滑测试的对偶读，$\theta$ 在负半轴可取光滑紧支延拓。该公式靠的是 t13t 的端点剖面公式。这里补足无界二阶矩传到负阶域的步骤。

取 $p_n(x)=x^2/(1+x^2/n^2)$，$h_n=G(p_n)\uparrow\kappa$。因 $|p_n'|^2\le4p_n$，对 $F_n=\theta(h_n/d)$，质量型二重对易子的乘法规则给
$$
              \tfrac12[F_n,[M^2,F_n]]
                    \le 4d^{-2}|\theta'(h_n/d)|^2 h_n
                    \le C/d .
$$
固定 $n,d$ 时可在 $h_n$ 的有界谱上用 Fourier 演算或一致 $C^2$ 多项式逼近。用 Fourier 演算时 $e^{ith_n}$ 在一阶图上的算子范数对 $t$ 至多线性增长，故二次型求导与积分合法，见[同一二重对易子 (2)](../../20261211-ising-c4-02-entropy/review/internal.md#有界剖面)。对 $F_n$ 与 $(4-F_n^2)^{1/2}$ 用能量公式后相加，得
$$
              \|M F_n u\|^2\le4\|M u\|^2+C d^{-1}\|u\|^2 .          \tag{4}
$$
先在 $\operatorname{Dom}M^2$ 上验证，按图稠密延拓。$F_n$ 与外动量 $k$ 强对易，故同式在左侧和右侧同时以 $\sqrt{M^2+k^2}$ 代 $M$ 仍成立。由有界谱演算中的强收敛，固定 $d$ 时 (4) 传给极限，且对每个 $s<1$ 在 $\mathcal H_*^s$ 上强收敛。先对一阶图输入插值，再按同一插值的一致有界性及稠密性即可。

在 $Y$ 的紧集上，用 [t13t 剖面式 (2)](../../20261211-conformal-locality/shellflux/profile.md) 于剖面 $x\mapsto p_n(x-Y)$，即在每个 $Y$ 处取固定的内部乘子 $h_n$。得 $h_n$ 在 $\zeta_{y,z}(Y)$ 上可换为
$$
      h_n^*(y,z,Y)=
           \frac{z-Y}{z-y}p_n(y-Y)+\frac{Y-y}{z-y}p_n(z-Y).
$$
允许 $Y$ 参数的方法同[配对稿 (4)](contact.md#固定频率上的读取)。也可先对 $Y$ 作紧支光滑截断，将 $Y\mapsto p_n(\cdot-Y)$ 以 $C_b^1$ 为值作 Fourier 级数，再用上游剖面乘子图界。迭代得多项式式子，固定 $n,d$ 时指数级数给 $e^{it h_n}$ 的相应式，再按 $t$ 积分给 $F_n$。指数增长只用于固定 $t$ 的级数收敛，积分使用一阶图上的线性增长。右侧光滑参数权的固定阶测试半范数也只随 $t$ 多项式增长。在共同紧集上 $h_n^*\to (Y-y)(z-Y)$ 于任意有限阶光滑拓扑。与 (4) 的正阶强收敛合用，得 (3)。

## 高横动量平均

由 02 [图全纯界 (4)](../../20261211-ising-c4-02-entropy/review/chirp.md#一枚切线上的全纯界)，在 $R<v<2R$ 有
$$
   \|D_R U_v\|\le C_f,\qquad
   \|D_R \partial_v^j U_v\|\le C_{j,f} R^{1/2-j}\quad(j\ge1).
                                                                    \tag{5}
$$
第一式由配对稿使用的有号角尾上盖。第二式把输入先写成 $Y_v^\natural$，因 $f(L_v)$ 已消掉两份真实剪切行。对输入用半径 $cR$ 的 Cauchy 估计，对截断用普通谱导数。$L_v$ 在 $f$ 或其导数的支撑内有界，$|\partial_v^j L_v|\le C_j v^{-j}|L_v|$。两枚质量截断的导数也满足相应 $O_j(v^{-j})$，不需要移动谱指标的图导数。

在平均配对的差中把 $1-\theta(\kappa/\delta)$ 移到 $B_\eta(v)$ 侧，按 (3) 写成联合测试，所含相位是 $e^{iv(y-Y)}$。因此在 $\zeta_{y,z}(Y)$ 上只需检验一份 $Y$ 上的正阶图测试。忽略一槽共轭的选择，其向量值系数是
$$
   C_R(y,z,Y)=
    \left(1-\theta\!\left(\frac{(Y-y)(z-Y)}{\delta}\right)\right)
      \int \omega(v/R)e^{iv(Y-y)} U_v\,\frac{dv}{R}.
$$
可在 $Y$ 端另乘固定大截断，$y,z$ 也取固定稍大的区间。因核的支撑在 $y\le Y\le z$，在前因子不为零处 $Y-y\ge c\delta$。若须在整个测试盒使用此界，可将 $1-\theta(t)$ 在 $t<0$ 上直接改为零，原本在零附近恒为零，不产生任何接触。

对任意给定的 $y,z,Y$ 混合微分阶 $m$ 和任意 $N$，$C_R$ 的这些导数在内部 $D_R$ 范数中都是 $O_{N,m}(R^{-N})$。实际用 (5) 对 $v$ 分部积分 $n$ 次，代价至多 $C_{m,n}R^{1/2}(R+\delta^{-1})^m(R\delta)^{-n}$，取 $n$ 充分大即可。换成 $M$ 的一阶图至多再花 $O(R)$。

这样可先将 $C_R$ 关于 $y,z$ 在稍大矩形作 Fourier 级数，固定紧支截断保证周期光滑。每个系数在 $\mathcal H_*^1$ 的范数至多 $C_N R^{-N}$ 乘模序号任意高次逆幂。用 t13t 的 $\eta\mapsto\zeta_\eta$ 在 $L^2(I\times J)$ 到 $\mathcal H_*^{-s}$ 上的有界性，每项只须乘 $\|\eta\|_2$。求和即得加入长度截断的任意幂误差。再由[配对稿 (1)–(2)](contact.md)得 (1)。

## 普通二次范数的代价

(4) 给 $\|D_v\theta(\kappa/\delta)U_v\|\le C$，因为 $v^2\delta\ge1$。按[配对稿 (3)](contact.md)的同一对偶测试，任一内部一阶图向量 $V$ 满足
$$
       |\langle V,B_\eta(v)\rangle|
                   \le C v^s \|D_v^s V\|\,\|\eta\|_2 .
$$
取 $V=\theta(\kappa/\delta)U_v$，用质量谱中的 Hölder 上盖 $\|D_v^s V\|\le\|V\|^{1-s}\|D_v V\|^s$。再对平均用 Hölder 即得 (2)。

**尚缺**　(2) 中的小长度仍大于自然尺度 $1/v$。$Z_v$ 在小长度上的集中不能直接传过 $f(L_v)$，反向也未从角窗得到这一部分的严格小量。用 (1) 排除缺陷需要有号配对的额外估计。
