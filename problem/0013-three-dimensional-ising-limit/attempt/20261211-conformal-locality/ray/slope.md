# 固定集附近的迹二点导数与整段响应

Lacia。沿用[短尺度记录 (1)–(5)](record.md)、[逐频率比较 (3)](diagonal.md)与[全部份额矩 (1)](beta.md)的手稿前提。特别取其 $\delta,W,D_{k,X}$，令
$$
        C(X)=2\langle T^E_{12}(0) T^E_{12}(e_3)\rangle_X,\qquad
        \dot b(X)=\left.\partial_t b(\sigma_t X)\right|_{t=0}.
$$
$C$ 连续且有统一正下盖，见 [Trace (3)][shear]。在固定集上它恰为 $C_T$。取 $m_k=(5/2)_k/(5)_k$。

## 一致小量

在全部实际切线上，$W(X)\to0$ 时有
$$
 \boxed{\qquad
     C(X)D_{k,X}(1)=\frac{3m_k}{8\pi}
                   \left(3b(X)-\frac12\dot b(X)\right)
                      +o_k(W(X)^2).
 \qquad}                                                           \tag{1}
$$
此式不再要求 $W/\sqrt b$ 有界。若 $W\le K\sqrt b$，误差为 $o_{k,K}(b)$。

证明取 $W_i\to0$ 的任意列，略去已经固定的点，抽子列使 $X_i\to X$ 且 $b_i/W_i^2\to a\in[0,1]$。将记录稿 (3) 的分母改成 $W_i^2$，仍按同一证明得到极限测度，且其 $e^{-M}$ 积分为 $4\pi a$。对 $t$ 在任意固定紧段，正热时积分
$$
          \frac{b(\sigma_t X_i)}{W_i^2}
               =\frac{e^{5t}}{4\pi}
                      \int e^{-M e^t}\,\frac{M^4d\rho_{\ell,i}}{W_i^2}
          \ \longrightarrow\
                \sum_h c_h e^{(6-2h)t},\qquad \sum_h c_h=a           \tag{2}
$$
在每阶导数下一致。左侧的积分在求导后仍有共同指数尾，右侧用极限插入二点式。$a>0$ 时各 $c_h$ 为原来按 $b_i$ 定标的系数再乘 $a$。$a=0$ 时谱全零，所有极限热波均零。此时[份额矩稿 (3)–(4)](beta.md)的远测证明逐字适用，先在固定分离距离传到零热波，再以一致余幂送远端，故 $D_{k,X_i}(1)/W_i^2\to0$ 也成立。

从而两种情形的 $C D_k/W_i^2$ 极限都是 $3m_k\sum h c_h/(8\pi)$。按 (2) 取值与一阶导数即得 (1)。同理若 $a>0$ 且该列都是 $b$ 沿流的局部极大点，则 (2) 对应的二阶导数必须非正。它等于 $\sum_h(6-2h)^2c_h$，故极限插入只在维数三。此处只用了逐点二阶必要条件，不要求极大的邻域统一。

## 沿任意停留段

写 $b_t=b(\sigma_t X),W_t=W(\sigma_t X)$，其余同。对任意有限 $I=[u,v]$，若全段 $W_t\le\epsilon$，则
$$
 \boxed{\ \int_I C_tD_{0,t}\,dt
       =\frac9{8\pi}\int_I b_t\,dt
              -\frac3{16\pi}(b_v-b_u)
       +o_{\epsilon\downarrow0}(1)
                    \left(W_u^2+\int_I b_t\,dt\right).\ }          \tag{3}
$$
余项与段长和切线无关。确实 $W_t^2$ 中来自 $u$ 以前的上确界为 $e^{-2\delta(t-u)}W_u^2$。来自 $s\in[u,\min(t,u+1)]$ 者也至多是此值的固定倍，因为 $b_s\le e^{6(s-u)} b_u$。对 $s\ge u+1$ 则
$$
      e^{-2\delta(t-s)}b_s
          \le e^{6+2\delta}
               \int_{s-1}^s e^{-2\delta(t-r)}b_r\,dr .
$$
把积分放大到 $[u,t]$ 后再对 $t$ 积，给 $\int_I W_t^2dt\le C_\delta(W_u^2+\int_I b_tdt)$。代入 (1) 即得。尤其在两端 $b_v=b_u$ 且 $W_u^2=O(\int_I b_tdt)$ 的这类段，主系数精确为 $9/(8\pi)$。远离固定集的段不受 (3) 控制，故未将此式在任意回归测度上直接积分成全局正性。

[shear]: ../../20261212-ising-trace-ward/shear.md
