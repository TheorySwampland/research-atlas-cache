# 壁磁与真空两磁共用一个体点伸缩接触

## 1　比较两种真实背景

采用[体迹差](flangle.md)、[有号磁首项 (1)–(2)][signed]、[清洁壳代表第 2 节](irlineforce.md)和各自候选输入。以下为纸面候选。仍取任一题定实际切线 $X$，$e=e_1$ 水平，$u=(re,t)$，$r,t>0$。$G(a)=E[\phi(0)\phi(ae)]$ 是同一切线的无壁真空二点。写
$$
 \begin{split}
   B_t(r)&=\left(\frac{r^2-t^2}{2r}\partial_r+t\partial_t\right)
                                               \log H_t(r),\\
    g(a)&=\frac{aG'(a)}{2G(a)},\qquad Z(t,r;a)=B_t(r)-g(a).
 \end{split}
$$
这里 $g$ 是带号的对数导数，$g_X(t)=\sqrt{G(t)}$ 仍指磁单位。$B_t(r)$ 的两个位置导数都在未将 $r$ 与 $t$ 关联时取。用[角向稿](flangle.md)的 $C_u(z)$。则有
$$
 \boxed{\quad
    Z(t,r;a)=
       \frac1{rH_t(r)}\int_{h>0} y_1 C_u(y,h)\,d^2y\,dh
          -\frac1{2G(a)}
                 \int_{\mathbb R^3}\kappa(\Theta(z),\phi(0),\phi(ae))\,d^3z .
    \quad}                                                        \tag{1}
$$
各体磁点都用同一物理半径的光滑小球截止；先作差后求和。壁根和无穷端无需相减。正壁与真空的均值、连通差不同，只有局部接触共用一个系数。

特别若任一实际切线上 (1) 对全部 $t,r,a$ 恒零，且[角向稿 (1)](flangle.md)对每个固定高度上的两半径恒零，则有 $1/2<d<1$ 和 $m_*>0$，
$$
    G(a)=a^{-2d},\qquad m(t)=m_*t^{-d},\qquad
    H_t(r)=\frac{2d m_*}{\pi}\frac{t^{3-d}}{(r^2+t^2)^3}.           \tag{2}
$$
确实角向稿给 $H_t(r)=2 b(t)t^4/[\pi(r^2+t^2)^3]$，故 $B_t(r)=1+t b'(t)/b(t)$。此式等于与 $a$ 无关的 $g(a)$，由滑动幂、$G(1)=1$ 和 $m(\infty)=0$ 即得。这样[指数率稿第 3 节](erate.md)的周期磁幅不可能通过这组检验。尚未由此将全部高阶磁矩确定。

## 2　局部估计

先说明在每个体磁点附近如何同时使用两种律。取半径 $\epsilon$ 的小球环，离其它根与壁有固定缓冲。$Y_\epsilon=T(B_\epsilon)$ 为支在该环内的应力，应变尺度化至二阶有界，取真空均值零。小球心记 $z_0$。将各清洁代表和中心磁点先分别向互离的小壳预测。中心磁点的模上盖 $C g_X(\epsilon)$，应力为 $O(1)$。这些局部预测都可使用真空核，给出小壳图样后与远处硬壁无关。应力取磁翻号偶代表，真空应力由偶代表给出，亦可将代表和其翻号平均。中心磁点为奇，故局部乘积为奇。

格上用[有号磁首项 (2)][signed]将此乘积传到固定小半径 $b$，$b$ 足以避开其它根和硬壁。若 $R$ 是格放大参数，主项为
$$
          c_{R,\epsilon}\,E[\phi_R(z_0)\mid\Sigma_b],
                           \qquad |c_{R,\epsilon}|\le C .
$$
$\Sigma_b$ 指该远球的分隔表，可用嵌入的格盒。误差在每一图样上为 $O_b(\epsilon^\gamma)$，因内组模 $O(g_{\lfloor\epsilon R\rfloor}/g_R)$ 抵消磁传递比的内尺度分母，余下固定因子 $g_{\lfloor b R\rfloor}/g_R$。该用法同[磁矩恢复第 2 节](edgeflowatlas.md)。对 $Y_\epsilon$ 单独一份的真空居中预测，固定外距上只须 $O_b(\epsilon^\gamma)$，由真空[实场分离赔率](fielddisk.md)即可，允许缩小 $\gamma$。

因而对 $F$ 为分离的 $D_0$ 或另一体磁点，其余皆按当前律，
$$
 \kappa(Y_\epsilon,\phi(z_0),F)
      = c_{R,\epsilon}\operatorname{Cov}(\phi(z_0),F)
                                 +O_{b,F}(\epsilon^\gamma)          \tag{3}
$$
按格上取差后传极限的意义成立。具体先在格上对 $\operatorname{Cov}(Y_\epsilon\phi(z_0),F)$ 作上述展开。变成三阶连通量还需减去 $E Y_\epsilon\operatorname{Cov}(\phi(z_0),F)$ 和 $E\phi(z_0)\operatorname{Cov}(Y_\epsilon,F)$，它们由 $Y_\epsilon$ 的单独预测都在误差内。$F$ 可先在固定小壁上预测。固定有限档，在真空取应力的有界连续偶磁柱逼近，所有中心用相同代表的平移副本，格上令中心在同一格点型，取整误差在固定支撑极限消去。于是 $c_{R,\epsilon}$ 对两种律、每个中心完全相同。先将 (3) 除以各自正二点并相减，再送格极限与柱逼近。单个系数不需收敛。局部密度上盖和分离壳预测同[角向稿第 3 节](flangle.md)。

## 3　两种速度

正壁侧用
$$
                       V(z)=2y_1z-|z|^2 e .
$$
它在壁上切向，在 $D_0$ 双零，故[角向稿第 3 节](flangle.md)的单圈 $O(1)$ 界乘上 $O(\epsilon)$ 即可去掉壁根，不用镜奇。远处按该稿第 2 节。$V(u)\cdot\nabla_u H_t(r)=2r H_t(r) B_t(r)$。在体点处从速度减去支在体点附近、等于刚性常数加反对称线性部的光滑速度，按 Ward 取出此导数。仍留下
$$
                       2r(z-u)+O(|z-u|^2).
$$
对余下速度用去小球截止后，支撑与体点分离，壁上切向，配对为零。恢复刚性速度即给上述导数。除以 $2rH_t(r)$，因 $e(V)=2y_1\mathbf1$，内区主积分就是 (1) 第一项，小圈另有导数落到截止的项。

真空侧用 $V(z)=z$，两个磁点在 $0,ae$。同法取出两个根上的常平移，和为 $aG'(a)$，除以 $2G(a)$。内区主积分为 (1) 第二项。大圈应变是 $O(1)$，两枚内磁点可先在固定互离壁上预测，合并读数到大圈有真空远场赔率的严格余幂，故大圈可去，二幂尾可和。

两边小圈上的二次速度误差直接按 $O(\epsilon g_X(\epsilon))$ 消失。正壁侧线性项除去 $2r$ 后与真空侧各点的线性项都是 $z-z_0$。所以导数打到截止的那份共同应变，按 (3) 在两边相减后只余 $O(\epsilon^\gamma)$，真空两根各有权 $1/2$。内侧纯迹积分中每一小档亦然。得到 (1)。注意 (1) 仅在相同小球族下作两种律的比较，未赋予 $\int\Theta\,\phi$ 独立的接触规范。

## 4　沿实际伸缩的传输式

设 $T=\log t$，$\tau=\tfrac12\log(1+r^2/t^2)$，固定 $c>0$。定义实函数
$$
      h_c(T,\tau)=\log\frac{e^{6\tau}t^3H_t(r_t(\tau))}{g_X(ct)} .
$$
对每个固定 $c$，$h_c$ 关于 $T\in\mathbb R,\tau\ge0$ 一致有界，由混高二点及滑动幂。且
$$
 \boxed{\quad
     Z(t,r_t(\tau);ct)
           =(\partial_T-\tfrac12\partial_\tau)h_c(T,\tau),
 \qquad \partial_\tau h_c=6-A_t(r_t(\tau)).
       \quad}                                                       \tag{4}
$$
这是直接链式法则。特别校正后的读数
$Z-(A_t-6)/2$ 正好是有界量 $h_c$ 的伸缩导数，沿任一轨道积分无论多长都有共同端点上盖。原始 $Z$ 则在每条 $\tau+T/2$ 常数的特征线上有相同性质。[符号稿](flsign.md)用它检验一种可能的同号原理。

[signed]: ../../20261211-tangent-uniqueness/higher/signed.md

