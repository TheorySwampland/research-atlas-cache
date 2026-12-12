# 迹二点的独立副本和时间轴投影

ising-c4-02，Lacia。此页只用[局部积分稿](length.md)的切线与迹二点记号、[不变测度 (1)](measure.md)及迹二点的正能谱。上游结论保留候选状态。方法取自[主端时间轴图](../axis.md)。此处将投影缩至真空二点所在的一维谱空间，不要求应力乘积的自伴性。

## 结论

取 $S=K\setminus F$ 上的不变正 Radon 测度 $m$，$0<\int b^k dm<\infty$，重标为一。下文定义的标量 $P^{(k)}_X(r)$ 仅由 $b_X$ 的正距数值确定。它满足
$$
                 \int_S P^{(k)}_X(1)\,dm(X)
                           \ \ge\ \tfrac12\,2^{-6k}.                \tag{1}
$$
若等号成立，则几乎处处有
$$
                  b_X(r)=b(X)r^{-6}\qquad(r>0).                   \tag{2}
$$
因此存在非空紧不变集 $K'\subset S$，其上 $b$ 为同一正常数。特别若每一非空紧不变集都含有一枚伸缩不动点，则 (1) 必为严格不等式。

## 标量的定义

记 $\nu_X$ 为单轴迹二点的 Laplace 谱，$b_X(t)=\int_0^\infty e^{-tE}\,d\nu_X(E)$。存在性也可只用[反射正性](../../20261211-conformal-locality/stress/separated.md)给 $b_X(t+s)$ 的 Gram 核和[正时间传递](../../20261211-conformal-locality/stress/kernel.md)得到。具体把位于正时间 $t$ 的迹插入向量以小概率窗逼近，内积极限为 $b_X(t+s)$。正时间平移为自伴压缩半群，给 $\psi(t+h)=e^{-hH}\psi(t)$。各 $e^{2tE}\langle\psi(t),d{\bf1}_E(H)\psi(t)\rangle$ 相容，先在有界能带再耗尽。令 $\rho_X=\nu_X^{*k}$，则
$$
 \int e^{-tE}\,d\rho_X(E)=b_X(t)^k,\qquad
                   \rho_X([0,L])\le C_k L^{6k}.
$$
后式在 $t=1/L$ 使用 $b_X(t)\le Ct^{-6}$。正距连续性及该界给 $X\mapsto\rho_X$ 模糊连续，因每个模糊极限由 Laplace 积分唯一确定，指数尾一致小。该卷积恰好是 $k$ 个独立副本在同一时间坐标上取真空点波张量积的总能量谱。

对 $f\in C_c^\infty(0,\infty;\mathbb C)$ 令 $\widehat f(E)=\int f(t)e^{itE}dt$，定义
$$
 P^{(k)}_X(r)=\sup_f
    \frac{\left|\int e^{-rE}\widehat f(E)d\rho_X(E)\right|^2}
         {\int (|\widehat f(E)|^2+|\widehat f(-E)|^2)d\rho_X(E)},
                        \qquad 0/0:=0 .                           \tag{3}
$$
显然 $0\le P^{(k)}_X(r)\le b_X(2r)^k$。测试取固定可数稠密表已足够，所以可测。伸缩对应 $E\mapsto rE$ 并把谱乘 $r^{6k}$，故
$$
               P^{(k)}_{\sigma_{\log r} X}(1)
                          = r^{6k}P^{(k)}_X(r).                    \tag{4}
$$

## 投影

记 $d=3k$，$\mathcal H_X=L^2(\rho_X)$，$v_X(r)=e^{-rE}$。取 $\mathcal H_X\oplus\overline{\mathcal H_X}$ 的闭复线性子空间
$$
       \mathcal G_X=
           \overline{\{(\widehat f,\overline{\widehat{\bar f}}):f\in C_c^\infty(0,\infty;\mathbb C)\}}.
$$
外层上划线表示共轭 Hilbert 空间。对其正交投影取第一对角块 $R_X$，则 (3) 就是 $\langle v_X(r),R_Xv_X(r)\rangle$。由同一可数表的 Gram–Schmidt 作直积分 $\mathcal G,R,v(r)$。$m$ 可为无限测度，因为只需要下式给出的有限平方范数。由不变性和归一化，
$$
                \int_S b_X(t)^k\,dm(X)=t^{-2d}.
$$
从而 $\int_S\rho_X\,dm=E^{2d-1}dE/\Gamma(2d)$。该等式可先用正 Laplace 测试，保证左侧在每个紧集有限。

于是直积分中同一函数 $h(E)$ 给一个等距嵌入
$$
            \mathcal L=L^2(\mathbb R_+,E^{2d-1}dE/\Gamma(2d)).
$$
$v(r)$ 全在这一空间并张成稠密子空间。后者由 Laplace 唯一性。设 $C$ 是逐点共轭，$W(s)h(E)=e^{ds}h(e^sE)=e^{isD_0}h(E)$。在 $\mathcal L$ 上，按[时间轴比较图 (2)](../axis.md)的条带延拓，
$$
  \operatorname{graph}\left(\xi\mapsto
             \overline{e^{i\pi d}C e^{-\pi D_0}\xi}\right)
                           \subset\mathcal G .
$$
在本页定义下，此步只要注意每一共同 $\widehat f$ 的图向量两分量在直积分中平方可积。它们在 $W(s)$ 下不变且复张成稠密，故为 $e^{-\pi D_0}$ 的图核。具体地，先以谱乘子 $e^{-\epsilon D_0^2}$ 把 Hilbert 空间中的逼近变成图范数逼近，再对各 $\widehat f$ 的 $W(s)$ 高斯积分作有限和逼近，最后令 $\epsilon\downarrow0$。

令 $R_0=(1+e^{-2\pi D_0})^{-1}$，在 $\mathcal L^\perp$ 补零。投影序给 $R\ge R_0$。由 $C D_0 C=-D_0$ 和 $C v(r)=v(r)$，
$$
        \langle v(r),R_0v(r)\rangle
                       =\tfrac12\|v(r)\|^2=\tfrac12(2r)^{-2d}.
$$
这证明 (1)。

## 等号

由 (4) 和 $m$ 不变，(1) 的等号传至所有 $r>0$。正性给 $R v(r)=R_0 v(r)$，所以 $\mathcal L$ 约化 $R$，限制恰为 $R_0$。定义在 $(0,1)$ 上的函数
$$
  u_s(\lambda)=\exp\left(\frac{is}{2\pi}\log\frac{\lambda}{1-\lambda}\right)
$$
在两端补一。$u_s(R)$ 是逐纤维酉，在 $\mathcal L$ 上是 $W(s)$，故
$$
          u_s(R_X)v_X(1)=e^{ds}v_X(e^s)
$$
对每个有理 $s$ 同时几乎处处成立。两边取范数，正距连续性及 $d=3k$ 给出 (2)。不必证明 $R_X$ 在端点无谱，也未用全未来锥上真空分离。

任取满足 (2) 的 $X\in S$，其整条轨道 $b(\sigma_sX)=b(X)>0$。由连续性，轨道闭包就是所需 $K'$。

## 与全律选择拼合

在[局部积分稿](length.md)的上游条件下，若 C 失败，必有 $S\ne\varnothing$。这一步只用 ising-c4-07 [长度稿末节](../../20261211-ising-c4-07-radial-comparison/drift/length.md)在 $K=F$ 时排除原格慢漂移的结论。由[测度稿](measure.md)，对所有充分大的有限整数 $k$ 均有 (1) 的测度。因此若 C 失败，至少有以下一项。

* 存在 $b$ 取同一正值的非空紧不变集。取其中任一极小集，由[磁加权选择](../weight.md)选出满支撑的加权概率。[磁轴图 (1)](../axis.md) 在其额外候选前提下必为严格不等式，否则该极小集都在 $F$。
* 对每个充分大的整数 $k$ 均存在 $0<\int b^k dm<\infty$ 的不变测度，使重标以后的 (1) 为严格不等式。

两项允许同时发生。若要排除第一项，只需处理 $b$ 恒正的极小集。若已排除第一项，要排除第二项，只须对无固定点部分上所得的测度证明某个充分大 $k$ 的 (1) 反向。**这两个上界均待证**。单用已知的磁加权概率、通常不变概率或 (1) 下界，尚未排除上述两项。
