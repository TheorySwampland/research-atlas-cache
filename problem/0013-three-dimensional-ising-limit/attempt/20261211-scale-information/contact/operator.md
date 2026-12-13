# 真空首根和一个对称二阶核给出任意方向的可加量

ising-max-04（t180），Lacia。候选。接[再加量 (1)–(4)](direction.md)和[两份正和 (1)–(3)](capacity.md)（f2c24132）、[两点下盖 (1)](weighted.md)（201a15cf）、09 [新标的负根间隙](../../20261211-ising-c4-09/projection/probe.md)（fcb7bd89）、[平均 (3)](../../20261211-ising-c4-09/projection/average.md)（fa576d9b）。仅用同一底表，未将分段各处的单个纯径向谱视作同一矩阵。

## 公式

沿用题定实际磁切线和[再加量](direction.md)的 $F(v)<1,\ b\ge0,\ b\ne0,\ F(v+R b)=1$，均为有界紧支体窗；$v\ge0$。记
$$
       H_x=h_x(v)=D_x J(v),\qquad
       \mathcal K_v(x,y)=\frac{J_{xy}(v)}{2\sqrt{H_x H_y}}
                           \qquad(x\ne y).
$$
在 $L^2(db)$ 上按此核对 $db$ 积分得算子 $K_{v,b}$。$K_1$ 是两份正和稿 (1) 中的一次齐次项，胞 $Q$ 仍只需来自固定有限张相邻二进网。则
$$
  \boxed{\begin{aligned}
        R^{-1}
          &\asymp F(b)+\|K_{v,b}\|_{2\to2}\\
          &\asymp F(b)+
             \sup_{Q:\,b_Q\ne0}\frac{D_{b_Q}^2 J(v)}{2 D_{b_Q}J(v)}
           \asymp F(b)+K_1 .
  \end{aligned}}                                                    \tag{1}
$$
实际还会证去掉三处 $F(b)$ 后，右边三个非负项互相可比。$v=0$ 时三者都为零，故在 (1) 中一般要保留真空项。前提无首端余量要求。

对 $d=|x-y|_\infty$，以 $x$ 为心记 $\tau_s(x;v)=\min(1,g_s J(v|_{Q_s(x)}))$。有
$$
 \boxed{\qquad
       \mathcal K_v(x,y)\asymp
          \sum_{s=2^j d,\,j\ge0}
                   g_s\tau_s(x;v)\sqrt{L_s(x;v)L_s(y;v)} .
       \qquad}                                                      \tag{2}
$$
特别，若 $0\le u\le v$，则 $\mathcal K_u(x,y)\lesssim\mathcal K_v(x,y)$ 逐点。式子中的归一化分母用平方根，与 09 平均稿中分母为 $H_x H_y$ 的 $k_{xy}$ 不同。

## 非负谱侧

方向分式的概率测度 $\omega_c$，$0<c\le b$，满足
$$
              -F(b)\le\lambda\le R^{-1},\qquad
      \frac{D_c^2 J(v)}{2 D_c J(v)}=\int\lambda\,d\omega_c .
$$
负半轴下盖用新标稿的消元，方向 $c$ 的负倒根模至多 $F(c)\le F(b)$。按再加量 (4)，有一枚 $c=b_Q$ 在 $[a/R,1/R]$ 的质量至少 $a$。故在这枚胞有
$$
                  \frac{D_c^2 J(v)}{2 D_c J(v)}
                              \ \ge\ a^2/R-F(b).
$$
所有 $c$ 又有 $D_c^2J(v)/(2D_cJ(v))\le R^{-1}$，$F(b)\le R^{-1}$，即得 (1) 第二行第一项。允许任意 $c\le b$ 仍然成立。

## 两种核的单位

两点下盖 (1) 乘 $\sqrt{H_y/H_x}$，在 $s\ge d$ 用 $H_y/H_x\asymp L_s(y;v)/L_s(x;v)$，即得 (2)。包含单调至常数来自 $W$ 及固定倍夹层，见[局部权 (2)](harnack.md)（6fa2cc58）。该算子为对称非负核，固定行有界体表下可直接在 $L^2$ 上使用，因 $J_{xy}/(H_xH_y)\lesssim g_d$ 且 $H$ 在紧集上有本行上盖，$g_d^2$ 局部可积。下文用核的逐项非负，不要求它的所有特征值非负。

令 $d\mu=H\,db$。通过 $f\mapsto \sqrt H\,f$ 将 $L^2(d\mu)$ 等距映至 $L^2(db)$，$K_{v,b}$ 对应于在 $d\mu$ 上用核 $k_{xy}=J_{xy}/(2H_xH_y)$。$k_{xy}$ 与下列非负核双向可比，
$$
              \sum_{\rm 网}\sum_{P\ni x,y}\tau_P \ell_P
                                                                   \tag{3}
$$
其中 $\ell_P=g_{s_P}\sup_P(1/H)$，$\tau_P$ 用 $v|_P$。确实 (2) 每档除以 $\sqrt{H_xH_y}$ 后是 $g_s\tau_s(x;v)\sup_{Q_s(x)}(1/H)$ 的常数倍，使用[局部增量 (1)](load.md)。球和网按两份正和稿 (2) 前的同一放大法互换。

在 (3) 中取 $f=\mathbf1_Q$，保留 $P\subseteq Q$，得
$$
       K_1\lesssim
           \sup_{Q:\,b_Q\ne0}\frac{D_{b_Q}^2 J(v)}{2D_{b_Q}J(v)}
                  \le\|K_{v,b}\| .
$$
反向只须估计每一网的
$$
             \sum_P\tau_P\ell_P\mu(P)^2
                   \left(\frac1{\mu(P)}\int_P |f|d\mu\right)^2
                     \lesssim K_1\int|f|^2d\mu.                   \tag{4}
$$
取内平均大于 $t$ 的各极大胞，全部子胞系数和由 $K_1$ 乘这些胞的总质量控制。每个极大胞内丢掉 $|f|\le t/2$ 仍有超过 $t\mu(P)/2$ 的积分，故极大胞总质量至多 $(2/t)\int_{|f|>t/2}|f|d\mu$。对 $2t\,dt$ 积分给 (4)，先取有限层后送极限即可。用 $|\langle f,K f\rangle|\le\langle|f|,K|f|\rangle$ 结束证明。

对 $b=v$，$R=1/F(v)-1$，由 (1) 还有
$$
                (1-F(v))^{-1}\asymp1+\|K_{v,v}\|.
                                                                    \tag{5}
$$
底表可有任意个贴近首端的排名。
