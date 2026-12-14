# 一对固定反射盒中的角投影，真空方差有界与反射范数的差别

## 1　同一张窗可用于全部切线

沿用[角投影稿](modecost.md)的输入和记号。另用[真面分隔与平面反射](shorttime.md)所用的候选输入及[两点 Laplace 表示第 3 节](criticalchannel.md)。设 $\theta$ 为第三轴坐标变号，$\pi$ 为零面实际读数。取任意固定
$$
     \varphi(c)=u(c_1,c_2)v(c_3),
     \qquad 0\not\equiv u,v\ge0,\quad u,v\in C_c^\infty,\quad
                               \operatorname{supp}v\subset(2,3).
$$
在正半空间的一只固定有界盒内，令 $I_j=[2^{-j-1},2^{-j}]$，$j\ge1$，
$$
 \begin{split}
    Y_{i3}(n)&=n_i n_3-\delta_{i3}/3,\\
    Q_j&=\int_{I_j}\frac{dr}{r^4G(r)}
       \int dc\sum_i\partial_i\varphi(c)
          \int Y_{i3}(n)\,
               X(c+rn/2)X(c-rn/2)\,d\sigma(n),\\
    Z_j&=E[Q_j\mid\pi],\qquad
    \mathcal G_N(j,k)=E[Q_j\,\theta Q_k]
                            =E[Z_j Z_k] \quad(1\le j,k\le N).
 \end{split}                                                       \tag{1}
$$
用 $d\sigma$ 表球面概率。每个 $Q_j$ 独立定义为双磁窗，核 $q_j(x,y)$ 在位置空间按 $dx\,dy$ 取密度。单个有限档时支撑避开对角，$L^2$ 定义由普通磁矩 Wick 上盖及平滑逼近给出，$E Q_j=0$。所有读数只需两点与四点。这里的反射作用在整个观察量上，包括两枚磁腿的位置。

**纸面候选定理。** 令 $W=\widehat G$，真实源范数为真空方差。每个有限实表 $(a_j)$ 都满足
$$
    \boxed{\quad
        \left\| W(D)^{1/2}\left(\sum_j a_j q_j\right)
                       W(D)^{1/2}\right\|_{2\to2}
                     \le C_\varphi \max_j |a_j| .\quad}             \tag{2}
$$
这里真空两条腿都乘平方根，与[角投影稿 (3)](modecost.md)中测试响应时的逆平方根互为对偶。可是同一批二次型的反射 Gram 有如下二分。
$$
 \boxed{\begin{aligned}
      X\ \text{固定}\quad&\Longrightarrow\quad
                       \sup_N \operatorname{Tr}\mathcal G_N<\infty,\\
      X\ \text{非固定}\quad&\Longrightarrow\quad
           \lambda_1(\mathcal G_N)\asymp_X N,\qquad
           \sup_N\sum_{l=2}^N\lambda_l(\mathcal G_N)<\infty .
 \end{aligned}}                                                     \tag{3}
$$
按非增次序。事实上 $\sum_{j,k\le N}\mathcal G_N(j,k)$ 在非固定时按 $N^2$ 双边增长。若把跨镜的两个 Wick 交叉项扣掉，这个双和只改变 $O(1)$。这说明尖锐的障碍来自真实连通四点。

因此一份与基点无关的窗形即可测试。除以两点 $G(r)$ 已在 (1) 明示。若能对全部实际切线证明 $\liminf_N \|\mathcal G_N\|/N=0$，便有 C。仅给出 (2) 还不控制该镜像配对。

## 2　任意壳系数的算子上盖

在 $e^{-ipx+iqy}$ 的 Fourier 核约定下，未乘 $W$ 的小壳核由
$\widehat{\partial_i\varphi}(p-q)$ 乘以下式求和得到，
$$
       \int_{I_j}\int Y_{i3}(n)e^{-ir n\cdot(p+q)/2}\,d\sigma(n)
                                         \frac{dr}{r^4G(r)} .
$$
记 $l=|p+q|/2$。角平均消掉零次和一次，故内积分的模不超过 $C\min((lr)^2,1)$。若 $l>0$，由[角投影稿 (2)](modecost.md)同一积分比较，全部壳内的绝对值积分之和不超过 $C/W(l)$。$l=0$ 时原值为零。故系数模至多一时，乘过真空后的核上盖为
$$
          C_N\langle p-q\rangle^{-N}
                       \sqrt{W(p)W(q)}\,W(l)^{-1} ,
                 \qquad \langle k\rangle=1+|k| .
$$
在 $|p|,|q|\ge1$，谱比较和滑动幂使最后的比值至多 $C\langle p-q\rangle^C$，因为 $l\le\max(|p|,|q|)$。这部分用 Schur 界。任一变量落在单位球时取核平方积分，$W$ 在零频局部可积，其余高频增长由快速下降支付。得 (2)。特别邻近档无需乘任何额外平滑权。

## 3　跨镜只剩一份向量

按[角投影稿 (4)](modecost.md)对未取配对的近对用外预测。正半盒距零面有正距，每处可用同一尺寸的小球外预测再条件到零面。中心分部及分离守恒给
$$
       Z_j=\ell_j V+E_j,\qquad
       \ell_j=\frac{2}{45}\int_{I_j}\frac{\gamma_X(r)}{r^3}\frac{dr}{r},
        \qquad
       V=\Pi_\pi\int\varphi(c)\partial_3\Theta(c)\,dc,
                    \qquad \|E_j\|_2\le C 2^{-j\delta}.             \tag{4}
$$
$V$ 只按球外代表投影到零面，不需要 $\Theta$ 有未投影的方差。这里未减任何交叉项，使用普通二点乘积的无迹方向差，故从 $\int \partial_i\varphi\, S_{i3}$ 得 $\int \varphi\,\partial_3\Theta/3$。前面有限个档可增大常数。各 $\ell_j$ 同号且模有统一正下盖及有限上盖。

验证一切非固定点都有 $\|V\|_2>0$。写 $b(r)=\langle\Theta(0)\Theta(re_3)\rangle$。令
$$
     F(w)=\iint v(t)v(s)\,\partial_t\partial_s
              b\big(\sqrt{|w|^2+(t+s)^2}\big)\,dt\,ds,
                              \qquad w\in\mathbb R^2 .
$$
这是把单根的纵导数与它的几何镜像相配的核，纵导数因反射已经反号。由投影的 Gram 表示，$F$ 是正定函数。它连续并按 $O((1+|w|)^{-8})$ 衰减，由[模板稿 (4)](area-loss.md)的分离预测和导数界。故 $\widehat F$ 连续非负。在 $w=0$，被积者中的二阶导数为 $b''(t+s)>0$，因为非固定时 $b$ 非零、衰减且为正 Laplace 混合。因此 $\widehat F$ 在某一开片严格正。于是
$$
       \|V\|_2^2=\int |\widehat u(p)|^2\widehat F(p)
                                  \frac{d^2p}{(2\pi)^2}>0 ,
$$
因 $\widehat u$ 非零且实解析。固定时投影恰为零。

从 (4) 得
$$
 \begin{split}
       \lambda_1(\mathcal G_N)&=
           \|V\|_2^2 \sum_{j\le N}\ell_j^2+O(1),\\
       \left\|\sum_{j\le N} Z_j\right\|_2^2
          &=\|V\|_2^2\left(\sum_{j\le N}\ell_j\right)^2+O_X(N).
 \end{split}
$$
第一式用迹上界及沿 $(\ell_1,\ldots,\ell_N)$ 的 Rayleigh 商下界，交叉项按 $\sum_j|\ell_j|\|E_j\|_2=O(1)$。其余特征值之和至多 $\sum_j\|E_j\|_2^2$，由投影到 $V$ 的正交补得出。若 $V=0$ 直接用迹。得 (3)。

最后，跨镜的 Wick 交叉核在两盒中全光滑，分别在两处角投影后有 $O(r^2s^2)$ 上盖。按磁下指数 $2\alpha>1$，$\int_0^{1/2} r^2dr/(r^4G(r))<\infty$，故这些项的双和绝对有界。上述 $N^2$ 贡献不能用同样的平滑交叉估计支付。
