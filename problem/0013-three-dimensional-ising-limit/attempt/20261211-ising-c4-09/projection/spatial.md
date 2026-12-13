# 宏观位置上的首根曲率，真实下盖与原格比较

Lacia，ising-max-09。候选。接[位置差的平方 (1)](suffix.md)、[负向积分 (2)](excess.md)（41a00e99）、[谱移 (3)](interlace.md)（1d694a9b）、[穿根系数 (1)–(3)](continuity.md)（688a480d）、[有源方向 (1)–(4)](active.md)（33b250bf）及 04 [排名变分 (1)](../../20261211-scale-information/contact/variance.md)（2a6f0934）。本页允许各个位置权在空间上连续变化，正负两侧可以接壤。

## 几何与二次型

在有源方向稿中保留 $e_D\ge e_0>0$ 的盒。用中央好面单位，取一侧整表 $f=h+k$，$h$ 为内表，$a=t f|_B$，$B$ 为中央有源格并。特别
$$
      F(f)=1,\quad F(h+c a)<1,\quad
                 J(h)\asymp1,\quad D_a J(h)\asymp1.
$$
不要求 $B$ 已空间分开。置
$$
        d\pi(i)=\frac{D_iF(f)\,da(i)}{D_aF(f)},\qquad
        \mathcal C(g)=
           \frac{D^2_{(g-\pi(g))a}F(f)}{D_aF(f)},\qquad
        V(g)=\operatorname{Var}_\pi(g).
$$
对任意实有界位置权 $g$，写
$$
                L(g)=\sup_{i,j\in B,\ i\ne j}
                         |g(i)-g(j)|(1+g_{|i-j|}) .
$$
其中 $g_s$ 为本场二点根，绝不是测试 $g$。上确界可以按 $da^{\otimes2}$ 的本质上确界。对 $V(g)>0$ 有
$$
  \boxed{\quad
      V(g)\left[c_1\exp\!\left(-C_1 L(g)/\sqrt{V(g)}\right)-C_1t\right]
             \ \le\ \mathcal C(g)\ \le\ C_1 V(g).
       \quad}                                                      \tag{1}
$$
常数只读保留门槛及模型。$V=0$ 时 $\mathcal C=0$。上盖和凸性对任意有界可测权都有效。下盖在 $L(g)=\infty$ 时不提供信息。特别在固定单位下取有统一 Lipschitz 常数的权，若方差有正下盖，则曲率亦有正下盖。

## 单个共同方向的第二根

先固定足够小的常数 $\epsilon>0$，记 $b=\epsilon a,\ v=f-b,\ u=h-b$。方向 $b$ 在 $v$ 上的第一枚正倒根为一，在 $u$ 上至多 $\epsilon/(c+\epsilon)$。有
$$
                   q_b(v)-q_b(u)=1+o_{\epsilon\downarrow0}(1).
                                                                    \tag{2}
$$
确实令 $S(s)=M(f-s a)/(M(h-s a)M(k))$。由穿根系数 (2)，在 $0\le s\le\epsilon$，$S'(s)=(1+o(1))S'(0)$。这里 $S'(0)\asymp D_aJ(h)\asymp1$，两份内荷变差为 $O(\epsilon)$，点响应之比为 $1+O(\epsilon)$，后者用有源方向的势上盖；贴面深度在删量下不增。于是 $S(\epsilon)\asymp\epsilon$，且 $\epsilon S'(\epsilon)/S(\epsilon)$ 给 (2)。

对方向 $b$ 的两张表使用谱移 (3)。其证明中的正谱计数非负和总量上盖不需要空间分离。由 (2)，若 $v$ 上第二枚倒根大于 $\epsilon/(c+\epsilon)$，则第一、第二两枚超出这个门槛的长度之和至多 $1+o(1)$。故第二枚倒根为 $o_{\epsilon\downarrow0}(1)$ 一致于行。取固定 $\epsilon$ 使它至多 $1/2$。在 $b$ 方向首倒根上用 04 排名变分 (1) 的实底角版本，得对应的二阶型至多 $2V(g)$。对 $F(v+b(1+s g)/\lambda(s))=1$ 隐微分，$\lambda(0)=1$，其一阶为 $\pi(g)$，二阶为 $\epsilon\mathcal C(g)$，故得 (1) 上盖。

## 在长段上对协方差积分

取 $v_z=f-(1+z)b$，$h_z^-=h-(1+z)b$，$0\le z\le Z_t=(2\epsilon t)^{-1}$。这些表都非负。方向 $b$ 首正倒根是 $(1+z)^{-1}$，在该根的法向概率仍为 $\pi$。如上节同一隐微分，这次满足
$$
           \frac{\lambda''(0)}{\lambda(0)}
                            =(1+z)\epsilon\mathcal C(g).
$$
代入位置差的平方 (1)，
$$
       \mathcal K_{v_z}(b;g)\ \ge\
           \frac{V(g)}{(1+z)^2}-\frac{\epsilon\mathcal C(g)}{1+z}.
                                                                    \tag{3}
$$
另一方面 $M(v_z)/(M(h_z^-)M(k))\gtrsim\epsilon$，沿删量非减。如负向积分 (2) 的逐对证明，按[两枚内标 (2)](inside.md)（fa576d9b）保留近对的几何因子，有
$$
          \Gamma_{ij}(v_z)\lesssim_\epsilon
                 (1+g_{|i-j|})^2 h_i(h_z^-)h_j(h_z^-)
                             \quad (i\ne j\in B).
$$
因此
$$
       \int_0^{Z_t}\sqrt{\mathcal K_{v_z}(b;g)}\,dz
              \lesssim_\epsilon
                   L(g)\int_0^{Z_t} D_bJ(h_z^-)\,dz
              \lesssim_\epsilon L(g).                             \tag{4}
$$
取 $Z\le Z_t$ 使 $(1+Z)\epsilon\mathcal C(g)\le V(g)/2$。则由 (3)–(4) 有 $\sqrt{V(g)/2}\log(1+Z)\lesssim_\epsilon L(g)$。取两种门槛中较小者，若零处已经超过则直接用 $\epsilon\mathcal C(g)>V(g)/2$，整理得 (1)。

## 两场同一权

在原格上取 $g$ 的格中心取值 $g_{\rm cell}$。固定 Lipschitz 上盖时，$g_{\rm cell}$ 与 $g$ 在有源区域一致差为 $o(1)$，因网宽趋零。两者共同加常数无效，故可先减去一个有界区域的参考值。利用二阶型半正定、(1) 上盖及 Cauchy，格化只动 $\mathcal C$ 和 $V$ 各 $o(1)$，尽管格化后 $L(g_{\rm cell})$ 可能无穷。格常值的两份 $\pi$ 在标签上完全相同，真格最优性给 $\mathcal C_Z(g_{\rm cell})\le\mathcal C_W(g_{\rm cell})$。于是
$$
         V_Z(g)=V_W(g)+o(1),\qquad
                      \mathcal C_Z(g)\le\mathcal C_W(g)+o(1).      \tag{5}
$$
沿同一空间概率弱极限，任意不在其支撑上恒定的 Lipschitz 测试两侧均有严格正曲率。这里的下界可以随测试变化，未推出两边二阶型相等。
