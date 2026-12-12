# 先选自旋再读两团的固定邻域

Lacia。沿用[中点稿 (1)–(5)](focus.md)、[有序三点 (1)–(4)](triple.md)及各自逐条实际切线的候选输入。另用 02 [四分之一阶 (1)、(3)][quarter]。仍写 $H=M^2,\ Q=\Lambda^2=p(x^2)$，$S$ 为静止自旋，$X_*=2S/M$，$h_X(R)=\sqrt{K_X(1/R)/R}$。记
$$
                       T_R=\frac H{\sqrt{H+R^2}},\qquad R\ge2 .
$$

## 有次序的结论

若开段缺陷 $D_X$ 不恒为零，给定任意两点分布
$p_*=(1-w)\delta_{-wr}+w\delta_{(1-w)r}$，$r>0,\ 0<w<1$。取其中任一位置 $x_*$，给定 $p_*$ 的任意固定 $W_2$ 开邻域 $\mathcal O$，$x_*$ 的任意固定开邻域 $I\Subset\mathbb R^\times$ 为一段。取 $0\le f\le1$ 光滑紧支于 $I$，在 $x_*$ 附近恒一，$C=C_{f\otimes f}$。则存在一枚固定的零自旋迹波 $v\in\mathcal V_\ell$ 使
$$
 \boxed{\qquad
       \liminf_{R\to\infty} h_X(R)\,
       \|\mathbf1_{\{p\in\mathcal O\}}\mathbf1_{\{X_*\in I\}}
                                     T_R C v\|>0 .
     \qquad}                                                       \tag{1}
$$
不交换两份锐投影。还可在 $X_*$ 右边插入 $\mathbf1_{\{M\ge R^\gamma\}}$，其中 $0<\gamma<1-\delta_+$。因为在其补上 $T_R\le R^{\gamma-1}M$，而 $Cv$ 有一次质量图。结论没有对缩小中的邻域给一致下盖，也未要求同一波适用所有开片。

## 选门

取 $0\le G\le1$ 为有限个 $p(g_i)$ 和 $Q$ 的光滑函数，$g_i$ 光滑紧支。要求函数于 $Q$ 紧支，其余变量可在有界取值范围之外截断。可取这样的门支在 $\mathcal O$ 内，且在更小邻域为一，因为弱收敛加二阶矩收敛正是 $W_2$ 收敛。取 $J\Subset\{f=1\}^\circ$ 含 $x_*$ 于内部。按 02 [单团 (3)–(6)][cluster] 的证明，在 $G=1$ 的小邻域再作该稿的位置截断，按[中点稿 (5)](focus.md)的二阶图逼近换成 $v\in\mathcal V_\ell$。该处只需保持固定的非零配对，因而有
$$
 E_v\left[G^2\mathbf1_{\{\exists x\in J:\ p((x-e,x+e))\ge c_0\}}\right]
                          \gtrsim h_X(1/e)^{-2}                    \tag{2}
$$
对足够小的 $e>0$ 成立，$E_v$ 表 $v$ 的未归一谱积分。

在有序三点稿 (2) 中令近对窗 $g$ 在 $J$ 邻域恒一，以 $G A_h,G C$ 代替两份乘子。注意
$$
        |\Gamma(G,A_h)|\lesssim_G h,\qquad \Gamma(G)\lesssim_G 1 .
$$
第一式因为 $A_h$ 梯度的主项对两端反对称，而 $G$ 梯度在 $\operatorname{supp}g$ 上一致 Lipschitz，故只留下同一窄对上两个梯度之差。$Q$ 的梯度为 $2x$，超出有界区域后仍不影响这个估计，第二式用 $Q$ 截断。于是
$$
 \begin{aligned}
     \Gamma(G A_h,G C)&=2G^2 T_h+O(h),\\
     \Gamma(G A_h)+h^{-2}(G A_h)^2&\lesssim G^2 T_h+h
 \end{aligned}
$$
其中 $T_h$ 仅在此两行表示[有序三点稿](triple.md)的积分。沿该稿 (1) 证明，左边可加 $G^2$，右侧频率项换成 $\|T_{1/h} G C v\|^2$。用 (2) 给出
$$
                    \liminf h_X(R)\|T_R G C v\|>0 .                \tag{3}
$$

## 与平滑门交换质量乘子

对[中点稿](focus.md)的两类输入、任意此类固定的 $G$ 和 $1/2<r<1$，有
$$
            \|[T_R,G]Cv\|\ \le\ C_{r,G,f,v} R^{-1+r}.                \tag{4}
$$
先取第一类波，$D=(1+H)^{1/2}$。先证
$$
                    \|D^{-r}[H,G]v\|+\|D^{-r}[H,G]Cv\|\le C .
                                                                    \tag{5}
$$
对 $G=p(g)$，从物理空间的 $H_g=b\,p(g(Y+\cdot))$ 取 $L_\omega$ 即得 $D^{2-r}p(g)v$ 有界。具体把 $g(t-Y)$ 在外变量 $Y$ 的紧支撑作带光滑截断的 Fourier 级数，窄 $b$ 带内除 $b$ 有界。对每项用 02 [四分之一阶 (1)][quarter]，$H\le2ab$ 的联合谱和横窗的固定阶上盖，频率求和同[中点稿 (3)](focus.md)。对 $G=Q$ 也有 $D^{2-r}Qv$ 有界，因 $bQ=H_{y^2}-bY^2$，$Y$ 在压缩时有界。四分之一阶稿 (3) 还给 $Q^2v,QHv$ 普通有界，后者用 $H=2ba-k^2$，将 $k^2$ 分部到外测试。只用这些图上盖及其同一有限轨道版本。

对 $G=\chi(Q)$，$\chi$ 光滑紧支，按一次图的对偶有
$$
       [H,\chi(Q)]v
           =\chi'(Q)[H,Q]v-4Q\chi''(Q)v .
$$
先以 $Q_l=p(x^2/(1+x^2/l^2))$ 作有界链式。$\Gamma(Q_l)\le4 Q_l$，且 $Q_l v\to Qv$ 在一次图，后者由 $Q^2v$ 普通有界、梯度在 $p$ 二次空间收敛和[距离稿](cusp.md)的平方型给出。$Q_l H v\to Q H v$ 在普通范数。$\chi'(Q_l)$ 一致保一次图并在此图强收敛，可先对质量二阶图向量用同一平方型。故等式传到极限。$\chi'(Q)$ 保持 $D^r$ 图及其反对偶。各个剖面和长度项按乘积法则合并，交叉项只需 $\Gamma$，有限维光滑函数由紧盒 Fourier 分解，付固定多项式代价即得第一项。对第二项，用
$$
               [H,G]C v=C[H,G]v-2\Gamma(G,C)v.
$$
$C$ 有界且梯度有界，故保持一次图及插值图。折角处按距离稿逼近。这证明 (5)。

设 $A_L=L^2/(L^2+H),\ w=Cv$。则
$$
              \|A_L[H,G]A_L w\|\le C L^r,\qquad L\ge2 .
$$
右侧 $A_L w$ 换成 $w$ 用 (5)。其差只需一次图，事实上
$$
 |\langle y,[H,G]z\rangle|
   \le C_G(\|My\|\|z\|+\|y\|\|Mz\|).
$$
由 $\Gamma(G)$ 有界、相位共轭的正性在对角上给出乘积界，再对缩放后的两输入极化。在 $y=A_L y_0,z=(1-A_L)w$ 时，两项均至多 $C\|y_0\|\|Mw\|$。因此
$$
   \|[H/(L^2+H),G]w\|\le C L^{-2+r}.
$$
最后对 $L^2=R^2+t$ 按 $dt/(\pi\sqrt t)$ 积分。按单侧谱演算和 $w,Gw$ 的一次图，分别收敛到所需两项，范数上盖为 $C_r R^{-1+r}$。

对第二类的真实迹波，按中点稿把原算子在 $n$ 截断。因固定 Poincaré 卷积含全时空平移磨光，真空误差在一次质量图也为 $O_j(n^{-j})$，任意固定 $j$。两份乘子都保一次图，且 $T_R\le M$，故可在最终两项换回。第一类常数对截断至多线性，先用 $1/2<r'<r$，再取 $n=R^{(r-r')/2}$，得 (4)。

## 次序

取 $1/2<r<1-\delta_+$，由 (3)–(4) 得 $\|G T_R C v\|\gtrsim1/h_X(R)$。选 $0\le\chi\le1$ 光滑紧支于 $I$，在 $f$ 的支撑的凸包上为一。由[中点稿 (1)](focus.md)，按 $M$ 二幂段求和得
$$
       \|(1-\chi(X_*))T_R C v\|
          \lesssim_\epsilon
             R^{-1}+\sum_{L\ge1\ {\rm dyadic}}
              L\min(1,L/R)L^{-4/3+\epsilon}
          \lesssim_\epsilon R^{-1/3+\epsilon}.
$$
取 $0<\epsilon<1/3-\delta_+$。同一界可用于 $\mathbf1_{\{X_*\notin I\}}$，再在左边乘 $G$，这才给出 (1)。没有使用位置门与自旋门精确对易。

[quarter]: ../../20261211-ising-c4-02-entropy/audit/quarter.md
[cluster]: ../../20261211-ising-c4-02-entropy/vertex/cluster.md
