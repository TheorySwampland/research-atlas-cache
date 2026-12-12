# 一个半球读数里最早出现的全矩差

仍取[单半球稿](hemisphere.md)的体域 $D$、两半球 $A,B$、原格真实单位和两份独立加噪后的边际。令 $X,Y$ 是两枚不同的实际磁切线，$k$ 为全空间上首次有不同矩核的次数。由翻号、矩确定性及分离点解析性，此数存在，为正偶数，且
$$
                 M=E Y^{\otimes k}-E X^{\otimes k}
$$
在 $D^k$ 的限制不为零。由该稿 (1) 和 Wick 界，$M\in L^2(D^k)$。

令 $R_n,S_n$ 分别趋向这两枚切线，信号系数 $s=\epsilon>0$。仍写
$$
            J_n(s,\lambda)= I_{\pi_n}(V_A;V_B\mid U).
$$
**结论。** 以下先对固定网格送桥强度趋于无穷，再比较网格，最后减弱信号。上下极限相同，
$$
 \boxed{\qquad
   \lim_{s\downarrow0}s^{-2k}
       \limsup_{n\to\infty}\lim_{\lambda\to\infty}J_n(s,\lambda)
       =\frac{1}{2 k^2 (k-2)!}
             \int_{A\times B\times D^{k-2}} |M|^2>0 .
       \qquad}                                                       \tag{1}
$$
可将上极限改成下极限。首个矩差是连通矩差，因较低阶矩相同。$k=2$ 时系数为 $1/8$，与[平面二点首项](fisher.md)一致。$k\ge4$ 时这里使用体积分，不需要预设二点在所有切线上已经选定。

## 固定网格的条件互信息极限

固定充分小的 $s$ 及有限表，写 $T$ 为 $U$ 到 $V$ 边际的二次最优映射，$L(x)=DT(x)$。则
$$
 \lim_{\lambda\to\infty} J_n(s,\lambda)
         =\tfrac12 E\log\frac{\det L_{AA}\det L_{BB}}{\det L}.
 \tag{2}
$$
证明中只在本节记 $r=1/\lambda$，$m$, $J=\nabla m$, $K=\nabla n$ 为[两侧曲率稿](score.md)的两份条件均值及导数，$n$ 用作函数时指反向条件均值。有限维桥的内积最优性极限和条件均值的紧集收敛见[单半球稿](hemisphere.md)式 (8) 之后。$m,n$ 分别收敛到 $T,T^{-1}$，两极限可取互逆的双 Lipschitz 版本，因为边际都满支撑。由同一曲率证明，在 $\lambda\to\infty$ 时 $L$ 的所有特征值在
$$
                  [(1-Cs^2)^{1/2},(1-Cs^2)^{-1/2}]
 \tag{3}
$$
内。具体地原边际曲率在 $[1-Cs^2,1]$ 内，给 $J,K$ 的上界为 $(1-Cs^2)^{-1/2}$，下界为 $1/(r+(1-Cs^2)^{-1/2})$，再传极限。$J$ 在第一边际的 $L^2$ 弱收敛到 $L$，由有界性和对光滑测试分部积分。反向导数弱收敛到 $DT^{-1}$，而 $DT^{-1}(T(x))=L(x)^{-1}$ 几乎处处。

条件 Cramér–Rao 给出矩阵
$$
       C_\lambda(U)=E[K(V)-r\nabla^2\log q(V)\mid U]-J(U)^{-1}
                                                    \succeq0 ,
$$
$q$ 是第二边际密度。对 $E\operatorname{tr}J^{-1}$，弱下半连续性给下极限至少为 $E\operatorname{tr}L^{-1}$，上极限由上式及反向弱收敛至多为同一数。因此 $E\operatorname{tr}C_\lambda\to0$，且 $J\to L$ 强收敛于 $L^2$。最后一点用 $\operatorname{tr}D^{-1}$ 在固定正紧谱区间上对 Hilbert–Schmidt 范数一致强凸，沿矩阵线微分两次即可。

给定 $U$，令 $\rho$ 为 $V$ 的条件律，$\rho_g$ 为同均值协方差的高斯，即 $\mathcal N(m(U),rJ(U))$。对 $\rho_g$ 用高斯对数 Sobolev 不等式，并在 $\rho$ 下把分数与 $V-m$ 配对，得
$$
              D(\rho\Vert\rho_g)
                  \le\tfrac12\operatorname{tr}(J C_\lambda).
$$
确实高斯精度矩阵为 $(rJ)^{-1}$，$\rho$ 的 Fisher 信息矩阵为 $E[-\nabla^2\log q(V)+\lambda K(V)\mid U]$。乘 $rJ$ 取迹再减维数，即为右侧的两倍。故此熵及两个块边际的相应熵均在平均下趋零。由于均值协方差匹配，$\rho$ 与 $\rho_g$ 的互信息之差恰为全熵缺口减去两个边际缺口。$\rho_g$ 的互信息由 $J$ 的分块行列式给出。强收敛及谱界即得 (2)。

## 弱信号的全密度差

用 $p_s,q_s$ 表两份报告相对白噪声 $\gamma$ 的密度，此处下标 $n$ 省略。令 $I_k$ 表 $k$ 重 Wiener 积分，规范为 $\|I_k(M)\|_2^2=k!\|M\|_2^2$，置
$$
                           h=I_k(M)/k! .
$$
下文统一沿 $s\downarrow0,n\to\infty$ 的对角列作证明，要求每个 $j<k$ 的两格全矩核的 $L^2$ 差为 $o(s^{k-j})$。对 (1) 中任一上极限或下极限的取值列，这可以通过在固定 $s$ 后把网格取得更细实现。确实每个固定阶全矩核有强收敛，见[固定盒密度稿](../../20261211-tangent-uniqueness/entropy/mismatch.md)。

高斯混沌展开给出
$$
       p_s,q_s\to1,\qquad
                 (q_s-p_s)/s^k\to h
                          \quad\text{于任意固定 }L^m(\gamma).
 \tag{4}
$$
对第一边际，第 $j$ 项为 $s^j I_j(E X_{R_n}^{\otimes j})/j!$。奇阶为零，偶阶 $j=2l$ 由 Wick 界和二点核 Hilbert–Schmidt 上盖，二次范数至多为
$$
          s^{2l}\frac{(2l-1)!!}{\sqrt{(2l)!}}\|E X_{R_n}^{\otimes2}\|_2^l
          \le (Cs^2)^l.
$$
任意固定 $m\ge2$ 只须再乘高斯超收缩因子 $(m-1)^l$。因此尾和按所需次幂一致可控。

任意固定次的 $1/p_s$ 矩也一致有界。给出细节。$\log p_s$ 凸，Hessian 为后验信号协方差，逐项零场上盖给 $\|\nabla^2\log p_s\|_{\rm HS}\le Cs^2$。梯度奇，故由高斯 Poincaré 有 $E_\gamma|\nabla\log p_s|^2\le Cs^4$。结合 $p_s-1=O_{L^2}(s^2)$，在概率至少 $1/2$ 的集合内 $|\log p_s|+|\nabla\log p_s|\le C's^2$。由凸性，任意点的 $\log p_s$ 下盖为 $-C's^2$ 乘一加到该集合的距离。高斯距离集中即得所需界。

于是
$$
       s^{-2k}D(q_s\gamma\Vert p_s\gamma)\longrightarrow
                                             \tfrac12\|h\|_2^2 .
 \tag{5}
$$
事实上用 $x=(q_s-p_s)/p_s$，$(1+x)\log(1+x)-x$ 与 $x^2$ 的比有界且在零处趋于 $1/2$。式 (4) 和负矩界给出除以 $s^{2k}$ 后的一致可积性。

## 输运的二阶能量

记 $v=T-\mathrm{id}$，$L=I+\nabla v$。在补齐的高斯正交补上 $T$ 取恒等。以下凡涉及密度和散度换元仍可在包含有限表的有限维空间中作。对第一边际负对数 Lebesgue 密度 $W$，由双 Lipschitz 换元及分部积分，
$$
 \begin{aligned}
 D(q_s\gamma\Vert p_s\gamma)
    &=E_{p_s\gamma}\{W(T)-W(U)-\log\det L\}\\
    &=E_{p_s\gamma}\left\{
           \operatorname{tr}(L-I)-\log\det L+
           \int_0^1(1-t)v^{\mathsf T}\nabla^2W(U+t v)v\,dt
                          \right\}.
 \end{aligned}
$$
这里 $E[\nabla W(U)\cdot v]=E\operatorname{div}v$。由 (3) 和边际曲率，结合 (5) 得
$$
       E_{p_s\gamma}\big(\|v/s^k\|^2+
                  \|\nabla v/s^k\|_{\rm HS}^2\big)
                       \longrightarrow\|h\|_2^2 .                   \tag{6}
$$
谱区间上 $z-1-\log z=(1/2+O(s^2))(z-1)^2$，没有按维数累加常数误差。

对光滑紧支的有限维柱函数 $f$，用 $T$ 的推前关系和 (6) 的二阶 Taylor 界，
$$
   E_{p_s\gamma}\langle v/s^k,\nabla f\rangle\longrightarrow E_\gamma[h f].
 \tag{7}
$$
设 $\mathcal L=\Delta-U\cdot\nabla$ 为标准高斯生成元。对另一同类柱函数 $g$，将 $\nabla v$ 分部积分，得
$$
 \begin{aligned}
 & E_{p_s\gamma}\left[
     \langle v/s^k,\nabla g\rangle+
     \langle\nabla v/s^k,\nabla^2g\rangle_{\rm HS}\right]\\
 &\quad=E_{p_s\gamma}\left\langle v/s^k,
       \nabla(-\mathcal L g)-\nabla^2g\,\nabla\log p_s
                      \right\rangle
             \longrightarrow E_\gamma[h(-\mathcal L g)] .
 \end{aligned}                                                       \tag{8}
$$
末项的 $\nabla\log p_s$ 在 $L^2(p_s\gamma)$ 下为 $O(s^2)$，由上节的 Hessian 界、奇性及第一边际 Poincaré 得到。故可在 (7) 中取 $f=-\mathcal L g$。

用 $g$ 逼近 $h/k$。具体先在 $k$ 阶对称张量上作有限坐标逼近，再对所得 Hermite 多项式作光滑截断。则 $g,\mathcal Lg,\nabla g,\nabla^2g$ 在高斯二次范数中均收敛到相应对象。由高斯分部积分
$$
           E_\gamma\big(\|\nabla g\|^2+\|\nabla^2 g\|_{\rm HS}^2\big)
                                    =E_\gamma|\mathcal L g|^2 .
$$
同时 $-\mathcal L(h/k)=h$。故 (6)、(8) 和固定 $g$ 的 (4) 给
$$
 \lim_{g\to h/k}\limsup_{s\downarrow0}
 E_{p_s\gamma}\left(\|v/s^k-\nabla g\|^2+
                \|\nabla v/s^k-\nabla^2 g\|_{\rm HS}^2\right)=0 .    \tag{9}
$$
内极限仍沿所取对角列。于是
$$
        s^{-2k}E\|L_{AB}\|_{\rm HS}^2
                    \longrightarrow k^{-2}E_\gamma\|\nabla^2_{AB}h\|_{\rm HS}^2
                    =\frac{\|\mathbf1_{A\times B\times D^{k-2}}M\|_2^2}
                           {k^2(k-2)!}.
$$
最后一步是 $k$ 阶 Wiener 积分求两次导数后的等距式。由 (3) 和[分块行列式](resolvent.md)式 (3)，(2) 的对数为 $(1+O(s^2))\|L_{AB}\|_{\rm HS}^2$。代入便得 (1)。若右侧为零，分离点解析性将使整份 $k$ 点矩核之差为零，矛盾。
