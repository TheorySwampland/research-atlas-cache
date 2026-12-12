# 只测远端那一团的方差

沿用[一次负转移 (1)](capture.md)、[按真实磁幂的图界 (5)](compact.md#按真实磁幂计的临界域)与[单磁长度支撑 (2)](../light/scalar.md#长度支撑)。仍固定一枚实际切线，$D^2=1+2ab$，$m(h)=\sqrt{hK_X(h)}$。这里不用[精确两位置的消去](drop.md)，可直接在一阶图中计算。下页将本估计用于极点。

## 两团的读数

设线段内部缺陷不恒为零。给定 $L,U$，沿用[方差稿](capture.md#一组固定的测试)的输入 $\psi=i_0 S_e$、负转移 $T$、输出横窗 $j$、插入点 $y\in I$ 及外磁位置 $Y'\in J>I$。用同稿的 $\theta,\chi,W,u,v,V$。取 $\operatorname{supp}\theta$ 完全落在 $I$ 右侧，$\theta=1$ 在 $J$ 的固定邻域。记
$$
  V_R=p\!\left(\theta(x)(x-v)^2\right),\qquad
  G_q=p\!\left(\theta(x)(1-\cos(q(x-v)))\right),\qquad q\ge1 .
$$
当 $W=0$ 将两读数置零。$V_R$ 是右团对 $V$ 的贡献。以下只在 $W$ 有正下界处求导。记 $K$ 为 $\chi$ 支撑，$K_Y$ 为包含 $i_0$ 的横向支撑的紧区间。固定充分小 $c_0>0$ 使 $2\sqrt{c_0}<\inf L$，置
$$
     n_R(h)=\int_{K_Y}
          \left\|\mathbf1_{\{(W,B,Y,T_0)\in K,\ V\le c_0h^2\}}
                         \frac{\sqrt{V_R}}h Z\right\|^2dY ,
                     \qquad 0<h<h_0.                               \tag{1}
$$
每个 $Y$ 用 $p$ 为平移 $Y$ 后的内部位置谱。各量在 $\Lambda\in L$ 上读。由[方差稿的几何](capture.md#输入乘子)有 $n_R(h)\le c_0|K_Y|m_*(h)$，其中 $m_*$ 是删去精确两位置后的管质量。这里只计**右团至少有两个位置**且按该团方差加权。无需 $n_R$ 随 $h$ 单调。左右反射后可使插入点在右，得左团版本，取对应的 $1-U$ 和反射后的小盒。

## 一次移槽

取 $0<\epsilon_0$ 充分小。若
$$
           \xi=j(b',Y')J F,\qquad
                    \mathbf1_{\Lambda'\le\epsilon_0 h}\xi=\xi ,
$$
其中 $F$ 是磁质量平方可积波，$\Lambda'$ 为输出长度，则
$$
   \boxed{\quad
       \big|\langle (1-\mu(\cos qx))\xi,T\psi\rangle\big|
          \le C\|\xi\|
              \left(qh^2+(qh)^2 m(h)\sqrt{n_R(h)}\right) .
      \quad}                                                        \tag{2}
$$
左边 $\mu$ 的 $x$ 是相对质心的位置，右团 $p$ 内的 $x$ 是加回质心后的位置。常数可依所选盒及固定切线。

在输出谱用撇号表示同一组读数。因 $\theta=1$ 在 $J$ 的固定邻域，
$$
       p'(1-\theta)\le C\Lambda'^2,\qquad
          |v'-Y'|=
          \left|\frac{p'((1-\theta)(x-Y'))}{W'}\right|
                                  \le C\Lambda'^2 .
$$
后一式用 $|x-Y'|$ 在 $1-\theta$ 非零处有正下界，且 $W'\ge1/2$。于是
$$
              |1-\mu(\cos qx)-G_q'|
                          \le C q\Lambda'^2 .                        \tag{3}
$$
这就给 (2) 中第一项，因为 $T\psi$ 是固定普通向量。

取 $P_h=\chi\eta(V/h^2)$ 如方差稿，使 $\eta$ 支在 $(-c_0,c_0)$ 并在零附近恒一。可相应缩小 $\epsilon_0$。有恒等式
$$
                \langle G_q'\xi,T\psi\rangle
                     =\langle (b')^{-1}\xi,T bG_q P_h\psi\rangle .    \tag{4}
$$
先在移槽前按[方差稿](capture.md#将四枚读数移到输出)插入 $P_h$。该步仍只用输出谱支撑。随后 $bG_q$ 是 $H_\theta,H_{x\theta},H_{\theta\cos(qx)},H_{\theta\sin(qx)}$ 的函数，因为 $v=H_{x\theta}/H_\theta$。这四个剖面都在整个插入窗为零。两槽所用的 $H_\theta$ 有共同正下界，可将乘子换成四个变量的紧支光滑函数。按[移槽 (3)](drop.md#一枚固定磁点)移过 $T$ 即得 (4)。若 $\xi$ 未知在一阶图，可直接按输出普通向量等式使用。确实应先对一般一阶图输出证明守恒读数的紧支光滑函数跨槽的恒等式，再在输出带的普通范数中延拓。对插入 $P_h$ 的步骤，四个 $L_g=b(p(g)-g(y))$ 中 $y$ 变化，可按 $I$ 分有限个小格，各格各用同一枚分隔函数。这由固定 $h$ 的紧集间有严格余量和 $g(y)$ 一致连续给出。于是对每一格的光滑横窗仍是普通输出向量等式，合并即够。

## 输入图

在 $K$ 上
$$
     0\le G_q\le q^2V_R/2,\qquad
                          \mathcal G(G_q)\le C q^4 V_R .            \tag{5}
$$
$\mathcal G$ 是[两团质量型](../midpoint/tube.md#二次型费用)的平方梯度。在使概率的点以速度 $l(x)$ 移动时，$v$ 的一阶变化为 $p(l d_v)$，
$$
                 d_v(x)=\frac{\theta(x)+\theta'(x)(x-v)}{W} .
$$
有 $p(d_v^2)\le C$。于是
$$
 \begin{split}
    d_G(x)={}&\theta'(x)(1-\cos(q(x-v)))+
                          q\theta(x)\sin(q(x-v))\\
             &-q\,p(\theta\sin(q(x-v)))d_v(x).
 \end{split}
$$
用 $|\theta'|^2\le C\theta$、$|x-v|$ 在 $\operatorname{supp}\theta'$ 有界、$|\sin t|\le |t|$，有 $p(d_G^2)\le C q^4 V_R$。这证明 (5)。

$P_h$ 的梯度平方至多 $C h^{-2}$，且只在 (1) 的指示集内出现。用 $V_R\le V\le c_0h^2$，得
$$
      |G_qP_h|^2+h^2\mathcal G(G_qP_h)
         \le C q^4 h^2 V_R\,\mathbf1_{\{(W,B,Y,T_0)\in K,\ V\le c_0h^2\}} .
$$
按[方差稿的型估计](capture.md#输入乘子)，$S_e=-2Z$ 且 $M^2S_e=0$ 于 $\Lambda\in L$，积分 $Y$ 得
$$
   \|bG_qP_h\psi\|+h\|D bG_qP_h\psi\|
                          \le C(qh)^2\sqrt{n_R(h)} .
$$
将[临界图界 (5)](compact.md#按真实磁幂计的临界域)用于 (4)，与 (3) 合并即证 (2)。这里未对精确两位置的谱投影求导。$V_R=0$ 时 (5) 同时消掉乘子及其梯度的贡献。
