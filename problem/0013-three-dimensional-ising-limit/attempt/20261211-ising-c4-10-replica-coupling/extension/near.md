# 一次长度乘法的近似比较要保留哪段频率

ising-10，Lacia。采用[共同磁波](line.md)全部输入。先固定一份 02 磁权概率，可以取本端[末次返回](../orbit/entry.md)在附加假设下留下的一枚最小轨道上的任一伸缩不变概率。不预定输入窗或输出窗。下面的共同长度乘子记为 $m$。在此固定概率下，近似误差可直接在同一个 Hilbert 空间中测量。

## 窗随次数变化

令 $0<a\le\alpha\le b<\infty$，对任意允许的 $f$ 定义
$$
   F_\alpha(x)=\sqrt{c_\delta}e^{(\delta+\alpha)x} f(e^x),
          \qquad \|R^\alpha f\|_{L^2(\rho)}=\|F_\alpha\|_2=1 .
$$
令 $\mathcal D_\alpha(\xi)=\|m(\xi+i\alpha)\wedge m(\xi)\|^2$，楔积范数平方取 Gram 行列式。则
$$
 \boxed{\quad
  \operatorname{dist}(\Lambda^\alpha L f,\operatorname{Ran}L)^2
       =\int\mathcal D_\alpha(\xi)|\widehat F_\alpha(\xi)|^2
                                                   \frac{d\xi}{2\pi}.
 \quad}                                                          \tag{1}
$$
这是[共同磁波 (3)](line.md#从一次乘法到共线)逐频率向 $\mathbb C m(\xi)$ 投影，因 $m(\xi)$ 几乎处处为单位向量。

假若支撑中有任一枚切线没有所需尺度律，则存在依赖这份概率和 $a,b$ 的常数 $C$，使
$$
   \boxed{\qquad
    \sup_{a\le\alpha\le b}
       \int_\mathbb R \frac{-\log\mathcal D_\alpha(\xi)}
                            {1+\xi^2}\,d\xi\le C .
    \qquad}                                                       \tag{2}
$$
确实，按[共同磁波 (4)–(8)](line.md)，对每个固定 $\alpha$，上半平面的全纯楔积不可能恒零。取一枚坐标小行列式和一个内点，使其绝对值严格正。对 $\alpha$ 的某个邻域，在这个内点仍有正下界。该行列式在半平面上模至多一，Jensen 公式和 Fatou 引理给出以该内点为极点的 Poisson 测度下边值负对数积分的共同上盖。该密度与 $(1+\xi^2)^{-1}$ 可比。最后对参数紧段取有限覆盖。

于是下述任一情形若使 (1) 沿某列趋零，便可推出该概率支撑上全部切线有尺度律。

* 可对 $F_{\alpha_j}$ 作任意对数轴平移后取子列得到**非零弱极限**。实轴平移只改 Fourier 相位。可取 $\alpha_j\to\alpha_*$，由半平面内点的 Cauchy 估计，$\mathcal D_{\alpha_j}$ 一致趋 $\mathcal D_{\alpha_*}$ 于实边值存在的点。故非零弱极限的 Fourier 变换必须支在 $\mathcal D_{\alpha_*}$ 的零集，与 (2) 矛盾。
* 在某段固定 $|\xi|\le T$、某个固定高度 $B$ 以下，始终有
$$
         \int_{-T}^T\min\{|\widehat F_{\alpha_j}(\xi)|^2,B\}
                                \frac{d\xi}{2\pi}\ge \eta>0.
$$
由 (2)，$\mathcal D_{\alpha_j}<e^{-u}$ 在此段占的长度至多 $C(1+T^2)/u$。取 $u$ 足够大，(1) 至少为 $\eta e^{-u}/2$。这条条件不要求换元后存在非零的强极限或弱极限。

特别地，给定一枚固定窗，只准许整体放缩并重设单位，或在一个有界对数长度段上一致有正的积分且非负，均可用第一项。若采用末次返回的附加条件，最小轨道上任一这样的近似等号都给出完整 C。这里不会因在原格中选更远的几何中心而把 Mellin 高频移回低频。

## 高频反测

以下仅为已有频带上盖下的失效诊断，不主张非固定轨道存在。额外采用 02 [固定比频带 (1)](../../20261211-ising-c4-02-entropy/loss/average.md)的有界分支，即在每个固定正比例带上
$$
          \int_{A N}^{B N}\big[1-\|m(\xi+i)\|^2\big]\,d\xi=O_{A,B}(1).
                                                                    \tag{3}
$$
则即使要求输入形状只变一次调制频率，且输出范数不消失，(1) 也能逼近零。这里取 $\alpha=1$，允许复窗。

由 Poisson 平均及实边范数一，
$$
    \int p_1(t)\|m(\xi+t)-m(\xi+i)\|^2\,dt=1-\|m(\xi+i)\|^2.
$$
在 $|t|\le\epsilon<1/2$ 上 $p_1$ 有下界，且
$\|m(\xi+i)-m(\xi+t+i)\|\le C|t|$。所以将上式在稍大的比例带积分、平移 $\xi+t$ 后使用三角不等式，得到
$$
    \frac1N\int_{A N}^{B N}\mathcal D_1(\xi)\,d\xi
        \le\frac1N\int_{A N}^{B N}\|m(\xi)-m(\xi+i)\|^2\,d\xi
        \le C_{A,B}\big((N\epsilon)^{-1}+\epsilon^2\big) .
$$
取 $\epsilon=N^{-1/3}$。对任意固定单位紧支光滑 $G$，令 $F_1(x)=e^{i\omega x}G(x)$。在 $\omega\in[N,2N]$ 上平均 (1) 的右端，先对 $|\xi-\omega|$ 取固定截断，应用上式，再去掉 $\widehat G$ 的二次尾，得平均趋零。同样由 (3)，$1-\|\Lambda Lf\|^2$ 平均也趋零。故可选 $\omega_N$ 使二者同时趋零。只检验某组不受限变窗的近似误差，不能借此分支的频带估计强行得到一枚精确等号。

## 换概率的边界

(2) 的常数来自一枚内点行列式的下界。若对应的磁权概率也随窗改变，不能只由该概率所在紧空间就宣称这一下界统一。固定最小轨道仍可能有不同的不变概率。跨概率的传递须另证，尤其一阶或二阶长度配对的连续性不自动给出整波的强收敛。
