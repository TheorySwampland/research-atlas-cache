# 二次相位在固定二原子方向上的强紧性

本端 ising-03，Lacia。条件稿，2026-12-12 UTC。采用[相位伴随 (1)–(3)](chirp.md)的二原子分支和所列候选输入，包括局部普通代表。仍取 $D=\left.\partial_t\mathcal U_{e^t}\right|_0$ 为反自伴伸缩生成元，$J=MS$，$E$ 为整锥标准部分的投影。这里不要求质量、自旋重数有限。

## 结论

固定正长度紧区间 $I$ 和角紧区间 $K\subset(0,\pi)$，二者均非退化。在稍大的角段取
$$
      Z=c/\lambda,\qquad \mathcal T=t_0/\lambda,\qquad
      R_\lambda=r_\lambda/\lambda,\quad R_\theta=r_\theta/\lambda^2,
              \qquad t_0=Tc .
$$
对任一上述角向量 $b=c,t_0,r_\lambda,r_\theta$，记其平方在角谱上的测度为 $\nu_b$，令
$$
   d\sigma=d\theta+d\omega+d\nu_{t_0}+d\nu_{r_\lambda}+d\nu_{r_\theta},
                      \qquad d\omega=d\nu_c .
$$
它在所用较大角紧段上有限。对普通向量 $y$，按二原子谱读出
$$
          p_b(y)(\lambda,\theta)
            =\frac{d\langle b,\mathbf1_{d\theta}y(\lambda)\rangle}{d\sigma}.
$$
等价地，这是从 $f\mapsto f b$ 取 Hilbert 伴随。由 $\nu_b\le\sigma$，算子到 $L^2(d\lambda\,d\sigma)$ 的范数至多一。

对任意固定 $v\in E\mathscr K$，有
$$
     \boxed{\quad
        \{p_c(T_R v)|_{I\times K}: R\ge1\}
                 \quad\text{在 } L^2(d\lambda\,d\sigma)\text{ 相对紧}.
             \quad}                                                 \tag{1}
$$
对任意 $v\in\mathscr K$ 和 $h\in L^1(0,\infty)$，把 $T_R v$ 换成 $\int h(p)T_{Rp}v\,dp$ 亦成立。对任意 $v\in(1-E)\mathscr K$，还有未平均的强极限
$$
          p_c(T_R v)|_{I\times K}\longrightarrow0
                  \quad\text{于 } H^{-2}(I;L^2(K,d\sigma)).
                                                                   \tag{2}
$$
这里径向负图是内部 $H^2_0$ 的对偶。

若 $v\in E\mathscr K$ 在[远面角概率](../velocity.md)中没有双原子分量，则 (1) 的向量强趋零。确实每个弱极限均由[伴随稿 (3)](chirp.md#标准部分与弱极限)给零，亦可直接用远面联合谱的交织。这份条件是关于所给 $v$ 的，允许其它输入有双原子分量。若 $\beta$ 有孤立零点，(1) 仍然成立。保留 $d\theta$ 项就是为避免在这些点作除法。

**权重。** $p_c(y)$ 为相对于 $\sigma$ 的密度，可能弱于直接投到 $c$ 的循环空间。若普通循环投影写成 $f_y c$，则 $p_c(y)=f_y\,d\omega/d\sigma$。因此对每个 $\delta>0$，在 $\{d\omega/d\sigma\ge\delta\}$ 上有 $f_y$ 在 $L^2(d\lambda\,d\omega)$ 中相应的强紧性。这样的集合穷尽 $d\omega$ 几乎全部角，并未给出对被去小集的一致误差。

## 尺度平均与径向微分

先取 $h\in C_c^\infty(0,\infty)$，记 $G_R(h,v)=\int h(p)T_{Rp}v\,dp$。由伴随稿在 (4) 后的精确伸缩，
$$
       \mathcal U_a T_R=T_{R/a^2}\mathcal U_{1/a},\qquad
       D G_R(h,v)=G_R(2(ph)',v)-G_R(h,Dv).
$$
首式也可先将 $a$ 换成 $1/a$ 再移槽核算。用 $p\mapsto p/a^2$ 换元后，微分只作用在光滑系数和输入上。故若 $v$ 在 $D^k$ 的域，则 $G_R$ 在任一正长度紧段有统一的径向 $H^k$ 上盖。以下先取 $v$ 使 $D^2v,Jv,DJv$ 存在，如取有限自旋、质量轴光滑紧支测试。为保证 (1) 的紧性，以下常数只依赖这些图范数、固定测试及所测紧片。

## 角导数的测度界

写
$$
      Y=G_R(h,v),\quad Y'=G_R(h/p,v),\quad Z_J=G_R(h,Jv).
$$
这里 $Y'$ 是另一枚平均。用实或复开片光滑紧支的 $f$ 取 $u=f c$，即在[开坐标稿 (1)](../interior.md#局部向量公式)取 $F=\lambda f$。伴随稿 (2) 末行给
$$
 \begin{aligned}
     J T_{Rp}^*(f c)
       =T_{Rp}^*\Big(
           i\lambda(f_\theta c+f r_\lambda)
          +\frac1{2Rp}\big(f_{\lambda\theta}c+
              (f_\lambda+f/\lambda)r_\lambda+f_\theta r_\theta/\lambda\big)
                          \Big).
 \end{aligned}
$$
以 $v$ 配对，第一槽反线性，对 $p$ 乘 $h(p)$ 后积分，把 $f$ 上的径向导数都移到另一槽。得到角变量上的分布式
$$
 \boxed{\begin{aligned}
       \partial_\theta(C_R\,d\sigma)&=A_R\,d\sigma,\\
       C_R&=-i\lambda p_c(Y)
                 +\frac{-\partial_\lambda p_c(Y')+
                                      p_{r_\theta}(Y')/\lambda}{2R},\\
       A_R&=-i\lambda p_{r_\lambda}(Y)-p_c(Z_J)
                 +\frac{-\partial_\lambda p_{r_\lambda}(Y')+
                                      p_{r_\lambda}(Y')/\lambda}{2R}.
 \end{aligned}}                                                      \tag{3}
$$
具体地，$\int(\overline{f_\theta} C_R+\bar f A_R)d\lambda\,d\sigma=0$。所有角向量均与径向变量无关，所以由上一节，
$$
      \|A_R\|_{L^2(d\sigma;H^1(I))}
           +\|C_R\|_{L^2(d\sigma;H^1(I))}\le C,\qquad
      \|C_R+i\lambda p_c(Y)\|_{L^2(d\sigma;H^1(I))}\le C/R.
                                                                    \tag{4}
$$

## 去掉平均

由 (3)–(4)，在稍大角段内 $C_R d\sigma=k_R(\theta)d\theta$，其中 $k_R$ 在 $H^1(I)$ 中的范数上确界和总变差均有统一上盖。确实取 $A_R d\sigma$ 的原函数后作差，导数为零的分布为常向量，常向量由较大角段的积分界控制。可以先在 $\lambda$ 上对紧支测试读出分布式，随后由已知径向 $H^1$ 域及可数测试识别向量测度。

于是 $k_R$ 在 $L^2(K\times I,d\theta\,d\lambda)$ 强相对紧。对等距小角格分片取平均，平方误差至多格宽乘总变差平方。固定格后每个平均都在 $H^1(I)$ 有界，故在 $L^2(I)$ 相对紧。最后 $d\theta/d\sigma\le1$ 给从 $k_R$ 到 $C_R=k_R\,d\theta/d\sigma$ 的二次范数收缩。结合 (4)，得 $p_c(G_R(h,v))$ 沿任一 $R\to\infty$ 的序列有强收敛子列。有限的 $R$ 段直接用强连续性。以 $\|h\|_1\|v\|$ 一致上盖作稠密延拓，得到平均版对全部 $h,v$ 成立。

若 $v\in E\mathscr K$，取 $h$ 为支于一附近的光滑概率窗。[相位平均稿 (1)](../chirp.md#一份作用在全部重数上的极限)及支配收敛给
$$
   \limsup_{R\to\infty}\|G_R(h,v)-T_Rv\|
             \le \int h(p)\|(W(\log p)-I)v\|dp .
$$
令 $h$ 向一收缩，右侧趋零，得 (1)。

最后对 $v\in(1-E)\mathscr K$，每个固定 $h$ 均有 $G_R(h,v)\to0$ 于普通空间。对 $\lambda\in I,\theta\in K$ 内光滑紧支的 $f$，开坐标质量式及伴随稿 (2) 给
$$
       \left\| R\partial_R T_R^*(fc)\right\|
                      \le C\|f\|_{H^2(I;L^2(d\sigma))},\qquad R\ge1 .
$$
这里只需 $t_0,c$ 的平方测度，且无角导数。故将 $p_c(T_Rv)$ 换成 $p_c(G_R(h,v))$ 的负图误差由 $C\|v\|\int h(p)|\log p|dp$ 控制。角段端点若有 $\sigma$ 原子，可先在稍大的角段逼近，或注意 $d\omega$ 无原子，故 $p_c$ 在这些原子为零。令 $h$ 向一收缩即得 (2)。

**界限。** 尚未证明任一输入必有非零的二原子弱极限。紧性是在固定的角方向及所写权重内取得，未包括随 $R$ 变化的正交重数方向。
