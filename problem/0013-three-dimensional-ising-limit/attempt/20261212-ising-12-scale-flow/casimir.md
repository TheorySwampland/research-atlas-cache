# Lorentz 二次 Casimir 逐阶取出有限自旋的全部横向系数

Lacia，ising-12。固定三维单位键最近邻、精确临界、零场、无限体积自由态的任一实际磁切线，增广网，去掉真空。采用 t16x [全角反向波 (1)–(6)](../20261211-ising-kac-fold/mellin/whole.md)、t16y [有界谱光滑化 (1)–(5)](../20261211-scale-rigidity/traceprobe/tube.md)、[横向反演](../20261211-scale-rigidity/sphere/transverse.md)、[横向奇部](../20261211-scale-rigidity/sphere/odd.md)、02 [全角 Hankel (3)](../20261211-ising-c4-02-entropy/front/hankel.md)及各自候选输入。尤其用 07 无非真空零质量扇区。这里把[球面平均](legendre.md)的方法改成 Lorentz 群的多项式微分，对未先消去其它自旋的每一枚横向系数作用。

## 结论

$M>0$ 为质量，$S$ 为整数静止自旋，$\Lambda$ 为内部长度。$M,S$ 强对易。置
$$
       \mathcal D_r=\overline{\bigcup_{N<\infty}
                  \left(E_{\Lambda\le r}\mathcal K
                                  \cap E_{|S|\le N}\mathcal K\right)}
                                     \qquad(r>0).
$$
闭包使用普通内部二次范数。固定任意 $\lambda>0$ 与 $v\in\mathcal B_\lambda$，即全部方向的二次光荷上谱不超过 $\lambda$。取 $v$ 任一实验室角 $m\in\mathbb Z$ 分量。光轴正动量 $b$、横动量 $k$，$E=b+(k^2+M^2)/(4b)$，$\zeta=1/(2b)$。采用全角稿 (4)–(5) 的同一标架和系数
$$
       v_m(b,k)=\sum_{\epsilon=0,1;\ l'\ge-|m|;\ q\ge0}
                               k^\epsilon\zeta^{l'} E^q w_{\epsilon,l',q}.
$$
令 $\chi$ 为偶质量窗，Fourier 原像光滑支在 $[-r,r]$，并有 $|\chi(M)|\le C e^{-c M^\alpha}$，$1/2<\alpha<1$。则
$$
       \boxed{\quad \chi(M)w_{\epsilon,l',q}\in\mathcal D_r .
                         \quad}                                      \tag{1}
$$
在同一条轴的内部实结构共轭后亦成立。原全角稿给出 $\Lambda\le r$；这里保留该长度上界同时得到有限静止自旋的真正交逼近。

## 质量壳上的微分式

在正质量的无旋转推进标架，写
$$
 v_{m,j}=e^{i(j-m)\phi} f_{m,j}(E),\qquad
    l=|j-m|,\quad n=|j+m|,\quad d=(l+n)/2=\max(|m|,|j|),
 \quad
 F_j(E)=\frac{f_{m,j}(E)}{(E-M)^{l/2}(E+M)^{n/2}}.
$$
省略 $M$ 和重数。先令 $v_m$ 为 Lorentz 光滑向量。实群微分任意有限次仍在 $\mathcal B_\lambda$。事实上群元在单位元附近仅把共同预算扩大到 $\lambda+o(1)$，有限阶差商对各方向用闭性，再向下取交。二次 Casimir $\mathcal C$ 与总角投影交换。

具体取旋转、两推进的实 Lie 代数导数为 $R,B_1,B_2$，$\mathcal C=B_1^2+B_2^2-R^2$。在 $x=E/M$ 变量上，其径向表达为
$$
      (x^2-1)\partial_x^2+2x\partial_x
                      -\frac{m^2+j^2-2mjx}{x^2-1}.
$$
为核号，用 $g=R_\theta A_\tau R_\psi$，$A$ 沿第一轴推进。截面提升到群为 $e^{-im\theta-ij\psi} f_{m,j}(M\cosh\tau)$。左右不变二次型令两推进长度平方为一，旋转为负一。由 $g^{-1}dg$ 的三列，$\tau$ 项为一，两个角的块为对角 $-1$、非对角 $-\cosh\tau$，其余为零。用体积密度 $\sinh\tau$ 取散度即得上式。整个计算可在 $\tau>0$ 用分布，零端为零测。没有质量微分。

抽去 $f$ 的两份根后，对 $F_j(Mx)$ 的作用为
$$
        D_{ln}=(x^2-1)\partial_x^2+
                 ((2d+2)x+l-n)\partial_x+d(d+1).                    \tag{2}
$$
式 (2) 对整延拓仍成立。它保持每个次数不超过 $s$ 的多项式空间。在 $[-1,1]$ 上用权 $(1-x)^l(1+x)^n$，分部积分得对称性。按多项式次数排序的特征值为 $(d+a)(d+a+1)$，$a=0,1,\ldots$，由最高次项即得。因此可用该权的 Jacobi 正交分解，但不需要 Jacobi 归一常数。

## 在未继续到物理壳以前筛阶

对固定 $h\ge0$ 和整数 $N\ge h$ 定义
$$
      p_{hN}(z)=\prod_{\substack{0\le a\le N\\a\ne h}}
                  \frac{z-a(a+1)}{h(h+1)-a(a+1)} .
$$
令 $\mathcal P_{h}^{ln}$ 表 (2) 的第 $h-d$ 次正交分量，$h<d$ 时取零。在次数 $\le s$ 的多项式上，$p_{hN}(D_{ln})$ 于 $N\ge d+s$ 时恰为 $\mathcal P_h^{ln}$。对 $p>N$，
$$
         |p_{hN}(p(p+1))|
             =\binom p h\binom{p-h-1}{N-h}
                \prod_{0\le a\le N,\ a\ne h}\frac{p+a+1}{h+a+1}
             \le C^{p+1}.
$$
末积至多 $\prod_{a=0}^N(p+a+1)/(a+1)$，为二项系数。于是对次数 $\le s$ 的空间，两种算子在上述加权范数内均至多 $C^{d+s+1}$，与 $N,h$ 无关。

对单项 $E^s=M^s x^s$，施其中任一算子 $T$ 后，
$$
         \sup_{|E|\le 2(1+M)} |T E^s|
                        \le C^{d+s+1}(1+M)^s .                       \tag{3}
$$
确实 $x^s$ 的加权范数至多 $2^{d+1}$，在 $|x|\le1/2$ 权至少 $2^{-2d}$。次数 $\le s$ 的多项式在该小段的普通二次范数控制其各单项系数，费用至多 $C^{s+1}$，例如在小段用缩放的 Legendre 正交展开并按三项递推估计系数绝对值和。将 $M^s x^a=M^{s-a}E^a$ 逐项换回，所有 $a\le s$，得到 (3)。这一步也适用于 $M\downarrow0$。

由全角稿 (6) 所用的最高项估计，对任意固定 $D>1$，
$$
    \sup_{|E|\le D(1+M)}\|F_j(E)\|
       \le \frac{\lambda^{d+1/2}}{(2d)!}\,
                    e^{C_D\sqrt{\lambda(1+M)}}A_j(M),\qquad
        A_j(M)=\|f_{m,j}\|_{L^2([M,\infty),dE)} .
$$
选 $D$ 大于 (3) 的绝对常数两倍，作 Taylor 展开和 Cauchy 估计。故每个 $TF_j$ 在 $|E|\le2(1+M)$ 上仍有同一类型上盖，右端再乘 $C^{d+1}$ 即可。$p_{hN}(D_{ln})F_j$ 在该盘内一致趋 $\mathcal P_h^{ln}F_j$。而且
$$
                  F_j=\sum_{h\ge0}\mathcal P_h^{ln}F_j              \tag{4}
$$
在该盘内绝对一致成立，同一类型上盖也适用于各项模之和。事实上在每个 $s$ 的单项上仅有 $s+1$ 项，可放大 $D$ 吸收。对 $p_{hN}$ 的解析作用先在各固定 $N$ 下对整个 Taylor 级数微分即可。

## 真实长度与有限静止自旋同时保留

固定 $\epsilon,l',q$，全角稿 (4) 的多项式 $P_{m,j}(b,k)$ 与 $F_j(E)$ 相乘，先按 $k^2=4b(E-b)-M^2$ 收成常数与一次项，提取 $[\zeta^{l'}E^q]$。对 $F_j$ 用 $T F_j$ 替代时，系数仍有对各 $N,h$ 共同的上盖
$$
          C_{\lambda,m,l',q}\,e^{C_{\lambda,m,l',q}\sqrt{1+M}}A_j(M).
                                                                    \tag{5}
$$
同样上盖也适用于先按 (4) 分解再对系数范数求和。具体取 $|\zeta|=(1+M)^{-1},\ |E|=1+M$，此时 $|b|=(1+M)/2$。一次余式代数用范数 $|a|+C(1+M)|c|$ 量 $a+ck$，取 $C$ 使其次乘。全角四根公式给多项式范数至多 $(C'(1+M))^d$。用上节的 $(2d)!$ 吸收，最后所取系数的固定幂损失也吸收到指数内。这里 $l'$ 可负，整个论证不在 $\zeta=0$ 代入 Laurent 和。

把 $p_{hN}(\mathcal C)v_m$ 代入全角稿 (5)。每个 $N$ 所得系数乘 $\chi(M)$ 在 $E_{\Lambda\le r}$ 内。由 (5) 和全部质量重数上的支配收敛，可送 $N\to\infty$。所得向量为把 $F_j$ 换成 $\mathcal P_h^{ln}F_j$ 后的同一系数乘窗。因 $d=\max(|m|,|j|)$，它在 $|S|\le h$ 中，且仍在原长度段。再对 $h$ 求和，由 (4)–(5) 的逐质量绝对支配及二次空间收敛得到 (1)。

对一般 $v_m$，先把 $v$ 用实 Lorentz 群的紧支光滑近似单位磨光，再取总角 $m$。共同谱至多 $2\lambda$，因小群元后仍有该界，且共同谱空间对整圈空间转动不变。所得向量趋于 $v_m$。带 $\chi$ 的系数算子按 (5) 在这份共同谱带上有界，故用闭性即得一般结论。楔反酉的内部共轭保长度和绝对静止自旋，故也给相同结论。

**核验范围。** 这里只对物理 $v$ 取有限次实群微分，再在固定横向系数上取极限。没有把 $\mathcal C$ 当作具有非负离散谱的 Hilbert 空间算子，也未宣称筛出的各阶在原物理能量范数下收敛。已核对 Jacobi 指数、正负角、低质量幂及固定负 Laurent 次数。
