# 双团内部留下小于半阶的调和波

ising-max-03，Lacia。用[纵推进 (1)–(2)](flat.md)、[配方 (1)–(4)](translate.md)、[基态 (1)](ground.md)及其候选输入。另用 02 [质量型 (1)–(3)][mass]、t16y [热核到余弦 (1)][tube]（Git blob `117ab71c6d9a`、`ab9995ea6dbc`）。全部在同一实际切线 $X$ 的换单位轨道上，$D_X$ 表线段内部缺陷。

## 结论

若 $D_X$ 不恒为零，任取 $2\beta<q<3/2$。可选两横中心、两团份额均在正紧带、粗纵位为零且纵推进谱紧的空间，按配方稿 (2) 分出两个质心。则内部 $\mathcal D$ 中有一份非零的局部波 $Z$，即相容的 $\mathbf1_{\sqrt W\le r}Z\in\mathcal D$，满足
$$
 \boxed{\begin{aligned}
       \|\mathbf1_{\sqrt W\le r}Z\|&\le C (1+r)^{q-1}
                                                      &&(r>0),\\
                      \cos(t\sqrt T)Z&=Z              &&(t\in\mathbb R),\\
        z(X_1,X_2)&=e^{-b(|X|^2+W)/2} Z .
 \end{aligned}}                                                     \tag{1}
$$
这里 $X_1,X_2$ 是质心坐标，$X$ 在 $|X|$ 处仅指这两个坐标。末式给出双团稿实际抽取的归一波。第二式按有限传播配对。严格 $q-1<1/2$ 用了题定磁二点上幂 $\beta<3/4$，不把 $\beta$ 当成实际标度维数。$T,W$ 不是先验指定的两个原内部算子的和。

## 两个位置的有限传播

仍用 $A_i=b a_i,\ U_i=V_i/b$，原网 $2A_i=M_i^2+k_i^2$。有
$$
     \cos(t\sqrt{2A_i})\mathbf1_{\sqrt{U_i}\le r}\mathcal H_i
                      \subset\mathbf1_{\sqrt{U_i}\le r+|t|}\mathcal H_i .
                                                                    \tag{2}
$$
$\Gamma_{2A_i}(U_i)=4U_i$，因为 $d_i$ 是距两中心的距离。用正则化的 $\sqrt{U_i+\epsilon}$ 再平滑截顶，$\Gamma\le1$。对这种有界乘子 $D$，二阶型给
$\operatorname{Re}(e^{sD}2A_i e^{-sD})\ge-s^2$，故共轭热半群范数至多 $e^{s^2 t}$，$t>0$。跨距 $l$ 优化得 $e^{-l^2/(4t)}$。截顶和正则化可撤去，非光滑剖面仍按配方稿 (3) 读。热核到余弦稿 (1) 的同一象限反演得 (2)。时间积分给正弦除根号的相同支撑结论。余弦的有界演算在能量紧空间上传递，用两侧连续截断再撤去余量，极限 $2ba$ 对 $\sqrt U$ 也有 (2)。

## 局部方程

写 $p_i$ 为含质心的概率。由纵推进稿 (1)，$u_i=\psi_i v_i$，
$$
 \psi_i=\psi(p_i(d_2(h_i\,\cdot\,))),\qquad
          \|v_i\|\le C h_i^{-p},\quad
          \|A_i v_i\|\le C h_i^{2-p},\qquad 2\beta<p<q .
$$
$v_i$ 包含 $F(b)$ 和同一归一因子。$\psi$ 的导数有界，$d_2$ 在两端窗的固定邻域分别为零和一。故
$$
 \Gamma_{2A_i}(\psi_i)
            \le C h_i^2 p_i(\{d_i\ge c/h_i\})
            \le C' h_i^4 U_i .                                    \tag{3}
$$
取 $\sqrt{U_i}\le L$ 上有界范数和 $\sqrt{2A_i}$ 图的测试 $w_i$，$L$ 固定。则
$$
                 |(2A_i)(w_i,u_i)|\le C_L h_i^{2-p}.               \tag{4}
$$
左侧是型。将 $\psi_i$ 移到测试一侧，主项由 $A_i v_i$ 控制。余项为 $[2A_i,\psi_i]$ 的配对。可先给 $v_i$ 加一个 $\sqrt{U_i}\le L+2$ 的光滑窗，在 $L+1$ 以内恒一，因隔开正距的型配对由 (2) 为零，取 $(1-\cos(t\sqrt{2A_i}))/t^2$ 的型极限即可。加窗后图范数 $O_L(h_i^{-p})$，由截断乘子的一致梯度界。两槽现在均在固定窗内，(3) 和正算子对实相位共轭给
$$
     |i[2A_i,\psi_i](w,w)|\le
                   2\|\sqrt{2A_i}w\|\,\|\sqrt{\Gamma_{2A_i}(\psi_i)}w\|.
$$
极化得余项同阶。这一步保留了 $d_2$ 在两中心附近**局部常数**的额外一幂。

令 $w_i$ 为 $\sqrt{U_i}\le L$ 的任意单位测试，先不要求图界。用
$\sin(s\sqrt{2A_i})/\sqrt{2A_i}$ 作用于它，得 $L+|s|$ 内的测试，图界至多 $1+|s|$。积分 (4) 得
$$
 \left\|\mathbf1_{\sqrt{U_i}\le L}
              (\cos(t\sqrt{2A_i})-1)u_i\right\|\le C_{L,t}h_i^{2-p}.
                                                                    \tag{5}
$$
该积分按型成立，由 $u_i$ 在半阶域和谱定理可直接验证。

在 $\mathcal P_0$ 的纵推进谱紧部分，定义 $\mathcal Z=e^{V/2}z$，只在有界 $\sqrt U$ 窗内取值。对任意紧支连续窗 $\chi(\sqrt U)$，$\chi(\sqrt{U_i})u_i$ 传入为 $\chi(\sqrt U)\mathcal Z$，因为它等于 $z_i$ 乘固定有界连续函数，$b$ 已在正紧带。故
$$
       \|\mathbf1_{\sqrt U\le r}\mathcal Z\|\le C(1+r)^q,\qquad
                          \cos(t\sqrt{2ba})\mathcal Z=\mathcal Z .
                                                                    \tag{6}
$$
第二式在 (5) 右槽先加 $L+|t|+1$ 内更大连续窗，依 (2) 不改变所读结果，故无须将未截断、范数发散的 $u_i$ 直接传入超积。

## 去两个质心

在配方稿 (2) 的表示，基态式给 $P_j z=i b X_j z$。所以 $z=e^{-b|X|^2/2}v$，$v\in\mathcal D$，且 $v\ne0$。置 $Z=e^{bW/2}v$，则 $\mathcal Z$ 在 $X$ 上是常数。取 $|X|\le r,\sqrt W\le r$，包含在 $\sqrt U\le\sqrt2 r$ 内，(6) 给
$$
                  \pi r^2\|\mathbf1_{\sqrt W\le r}Z\|^2
                                        \le C(1+\sqrt2 r)^{2q}.
$$
$r\ge1$ 即得 (1) 的增长阶，小 $r$ 用单调性。

最后对 $\varphi\otimes w$ 用 (6)，$\varphi$ 光滑支在 $|X|\le l$，积分为一，$\sqrt W\le r$ 于 $w$。余弦作用后仍支在 $\sqrt U\le\sqrt{r^2+l^2}+|t|$，故可对 $X$ 作普通向量积分。由 Fourier 变换，此积分取零频，恰为 $\cos(t\sqrt T)w$。确实 Fourier 侧的乘子逐频强连续，故零频也成立。送 $l\downarrow0$ 得 $\cos(t\sqrt T)$ 在 $\sqrt W$ 上也至多单位速度。对 $Z$ 配对得 (1) 第二行。这里既未把有限横二阶矩的余项置零，也未使用单中心弱零下界来替代 $T$ 的下界。

[mass]: ../../20261211-ising-c4-02-entropy/review/internal.md
[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
