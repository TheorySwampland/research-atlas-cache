# 用短时间的余弦窗逼近较长的热时间

ising-max-10，Lacia。接[局域磁波 (1)–(7)](packet.md)（f4c658e2）、[能带等距 (1)](isometry.md)（6b7f8eaf）、[中间段预测 (1)–(10)](medium.md)（ba836a5b）及所列候选前提。这里给出单侧逼近的显式费用，后面还用波函数而非其极限。

## 长度的增加

局域磁波稿 (1) 中的 $\tau=N/u^2=O(1)$ 可放宽至
$$
                        \tau=o(\log N)
$$
而保留 $N\tau\to\infty$。因此中间段稿的完整相对渐近仍成立于
$$
 \boxed{\quad
                 j(R-1)\to\infty,\qquad
                 \sqrt j(R-1)=o(\log j).
       \quad}                                                       \tag{1}
$$
附带条件和原稿相同。只须证明 $\tau\to\infty$ 的子列。中间段稿及投影常数稿中，除去局域磁波的引用，只用 $u\to\infty,\ u/N\to0$。

## 指数费用

用变换 $\widehat h(z)=\int h(s)e^{isz}ds$。给定 $\epsilon>0$，存在 $\eta_0>0$，对所有 $0<\eta\le\eta_0$ 有 $h_\eta\in C_c^\infty(-\eta,\eta)$，使
$$
 \boxed{\begin{aligned}
  |\widehat h_\eta(z)-e^{-z/2}|&\le\epsilon(1+z)^{-4}
                                            \qquad (z\ge0),\\
  \|h_\eta^{(k)}\|_\infty&\le C_{k,\epsilon}\exp(C_\epsilon/\eta).
 \end{aligned}}                                                     \tag{2}
$$
正轴上 $\widehat h_\eta$ 及各阶导数有共同的任意次快降界，常数可依 $\epsilon$。构造如下。取偶实光滑紧支密度 $b$，支在 $[-B,B]$，$B\ge1$，使 $\widehat b(y)$ 在任意预定有限个 Schwartz 半范数上充分接近 $e^{-y^2/2}$。可将标准正态密度光滑截断再归一。置
$$
    \lambda=\eta/(2B),\qquad
     m_\lambda(z)=\int b(s)\cos\big(s\sqrt{z+\lambda^2 z^2}\big)\,ds .
                                                                    \tag{3}
$$
平方根的两值给出同一整函数。对 $z\ge0$，先用 $\sqrt{z+\lambda^2z^2}\ge\sqrt z$ 和变换快降，再用
$|e^{-(z+\lambda^2z^2)/2}-e^{-z/2}|\le C\lambda^2 z^2 e^{-z/2}$，可得 (2) 首行。高阶导数的正轴快降由复合求导，零点附近用余弦级数。

为证支撑，在 $z=x+iy$ 处有
$$
       |\Im\sqrt{z+\lambda^2 z^2}|
                   \le \lambda |y|+1/(2\lambda).
$$
确实根内是 $(\lambda z+1/(2\lambda))^2-1/(4\lambda^2)$，取虚部平方公式即可。对 $|z|\ge2/\lambda^2$ 根的模至少 $c\lambda |z|$。对 $s$ 分部任意固定次并在余段用直接上盖得
$$
         |m_\lambda(z)|\le C_{p,b}\lambda^{-2p}
                (1+|z|)^{-p}\exp\big(B/(2\lambda)+\eta|y|/2\big).
                                                                    \tag{4}
$$
故逆变换 $h_\eta$ 光滑，移线给支在 $[-\eta/2,\eta/2]$，沿实线积分得 (2) 第二行。固定次导数和半范数内的 $\lambda$ 多项式可一并吸收。取 $b$ 固定不作精度要求时，只要积分一，仍有 $m_\lambda(0)=1$，正轴上 $|m_\lambda(z)-1|\le C_b z$ 和共同快降。

## 应用

在局域磁波稿第二种长度次序中固定很小的块宽 $l$，令 $\eta=l/\tau$，模板取 (2)。该稿 (3) 的正轴因子随列变化，但 (2) 和正轴共同快降仍给 (4)、(5)。此时 $Nl,ul\to\infty$。对大动量补集的换元，质量累计比中 $N/u\le N$，直接用 $N$ 的多项式即可，因为 $l$ 固定。单盒在 $l$ 的单位下，实际时间窗
$(l/\tau) h_\eta(l\,\cdot/\tau)$ 的每个固定阶半范数为 $N^{o(1)}$。由能带等距稿 (1) 的证明，只付固定有限阶半范数的多项式。也可将模板除以一个 $N^{o(1)}$ 使指定的有限个半范数共同有界。于是原稿末段扣真空的费用为
$$
      N^{-\sigma/2+o(1)}
              l^2 h_U(\sqrt{N/l})^2/N=o_l(l^2 D/N),
                    \qquad 0<\sigma<1 .
$$
最后用 $h_U(\sqrt{N/l})^2/D\lesssim_l\tau^{\delta_+}$。故截模后各盒仍可按真实真空尺度上盖，先 $N\to\infty$，再缩小 $l,\epsilon$。这就证明所述扩大。没有在 $\tau\asymp\log N$ 时将固定长度盒所付的指数放大略去。
