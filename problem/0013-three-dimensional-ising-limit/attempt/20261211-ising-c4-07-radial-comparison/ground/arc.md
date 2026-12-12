# 沿球面法向轨道比较二次热流

本端 ising-c4-07，Lacia。采用[变高度稿 (1)–(5)](diagonal.md)、t16v [刚体推进 (2)](../../20261211-tangent-uniqueness/shell/ground/boost.md)、[二次权通量](../../20261211-tangent-uniqueness/harnack/rotation/flux.md)、[二次时钟递增类](../review-heat/strict.md)、[首态 (1)–(2)](../review-heat/ground.md)及各自候选前提。固定任一实际切线，$w(x)=1+|x|^2$，$B=B_{1,0}=L_w$，$B_{t,z}=t^{-1}L_{t^2+|y-z|^2}$，$G_s=e^{-sB}$。写 $P\preceq Q$ 若二者的中心化差 $Q-P$ 对所有递增类二次向量的配对非负。这里考察的向量本身均中心化。

## 显式上盖

对起点 $x\in\mathbb R^2$ 和时间 $s>0$ 置
$$
   d_s(x)=1+w(x)\sinh^2 s,\qquad
   z_s(x)=x/d_s(x),\qquad
   t_s(x)=w(x)\sinh s\cosh s/d_s(x).
$$
令 $u_t^z$ 为正高度磁点预测，$f$ 为光滑紧支实窗，定义
$$
      U_s(f)=\int f(x)u^{z_s(x)}_{t_s(x)}\,d^2x,
                   \qquad U_0(f)=\xi(f).
$$
则对每个 $s>0$ 有
$$
 \boxed{\begin{aligned}
 0\preceq G_s \xi(f)&\preceq U_s(f) &&(f\ge0),\\
   s^{-2}(U_s(f)-G_s\xi(f))&\longrightarrow V(w f)
                         &&(s\downarrow0,\ \text{于二次空间}).
 \end{aligned}}                                                     \tag{1}
$$
这给 t16x [单腿修正](../../20261211-ising-kac-fold/generator/velocity.md)的一个保号有限时近似。第一行只给对偶次序，未把差断言为递增函数。

进而对 $a,b\ge0$、$f,h\ge0$ 有
$$
 \boxed{\quad
 0\le(\xi(f),G_{a+b}\xi(h))
     \le\iint f(x)h(y)\,
       K\!\left(
        \sqrt{\frac{|x-y|^2+w(x)w(y)\sinh^2(a+b)}{d_a(x)d_b(y)}}
           \right)d^2x\,d^2y .
       \quad}                                                       \tag{2}
$$
$K$ 是本切线的体磁二点。允许在 $a+b$ 给定时逐对 $x,y$ 优化右端的分拆，详见下文。

## 有限时正余项

由刚体推进，固定 $t>0,z\in\mathbb R^2$ 时
$$
     B u_t^z
        =t B_{t,z}u_t^z
               +(1+|z|^2-t^2) A u_t^z+2t z\cdot\nabla_z u_t^z .
$$
确实相减后的法向权为 $1-t^2-|z|^2+2z\cdot y$，且 $J_i u_t^z=z_i A u_t^z+t\partial_{z_i}u_t^z$。直接微分给
$$
       t_s'=1+|z_s|^2-t_s^2,\qquad z_s'=-2t_s z_s,\qquad
                    (\log d_s)'=2t_s .
$$
因 $\partial_tu_t^z=-A u_t^z$，得
$$
     (\partial_s+B) U_s(f)
        =\int f(x)t_s(x) B_{t_s(x),z_s(x)}
                           u_{t_s(x)}^{z_s(x)}\,d^2x=:W_s(f).
                                                                    \tag{3}
$$
对每个固定正时间紧段，所有预测均有正距的共同有界壳代表，式中 $B$ 作用和高度及位置微分在二次空间合法，见[变高度稿 (3) 后](diagonal.md)。正磁点预测在递增类中，以正高度的磁窗预测逼近即可。其梯度非负。若 $f\ge0$，则 $0\preceq W_s(f)$，因为与任一递增类向量的正 $B$ 热平滑配对，用两梯度非负和共同型域即得非负，再送平滑时间到零。递增类由格上 FKG 两两配对非负，且被 $G_s$ 保持，所以对偶次序同样被 $G_s$ 保持。

为处理起点，说明
$$
       U_s(f)\longrightarrow\xi(f),\qquad
              W_s(f)/s\longrightarrow 2 V(w f)
                           \quad\text{于二次空间}.                 \tag{4}
$$
固定 $f$ 的支撑邻域内，$x\mapsto z_s(x)$ 在小正 $s$ 时为到其像的微分同胚，且所有固定阶导数趋于恒等映射的导数。记 $h_s$ 为 $f(x)d^2x$ 按此映射的像密度，支在固定紧集，$h_s\to f$ 于光滑拓扑。令 $q_s(z_s(x))=t_s(x)/s$，则 $q_s\to w$ 在该区域于光滑拓扑且有统一正下盖。在[变高度 (3)](diagonal.md)中将 $w$ 作为代入高度的部分换成 $q_s$、窗换成 $h_s$。全部固定阶上盖一致。对每个固定 Fourier 频次只需将窗 $h_s e^{in\omega q_s}$ 换成其光滑极限，得到 (4) 首项。对 $W_s$，被积算子是 $t^2 A u_t^z+L_{|y-z|^2}u_t^z$。首项除 $s$ 后由 $s A X_{s q}(h)\to0$ 与相同的代入趋零；后一项用 t16x [强入口 (1)](../../20261211-ising-kac-fold/generator/strong.md)，固定阶代入上盖就是[变高度 (2)](diagonal.md)证明中除去水平一次项后的上盖。因此得到 $2 V(w f)$，证 (4)。

由 (3)、(4) 有反常积分恒等式
$$
               U_s(f)-G_s\xi(f)=\int_0^s G_{s-u}W_u(f)\,du .       \tag{5}
$$
取对偶符号及小时间的二次极限，得 (1)。

## 两侧各走一段

$G_b\xi(h)$ 和 $U_a(f)$ 都是递增类向量。连续使用两次 (1)，得
$$
    (\xi(f),G_{a+b}\xi(h))
       \le (U_a(f),G_b\xi(h))\le (U_a(f),U_b(h)).
$$
末端磁点按镜像配对，直接代数给
$$
    |z_a(x)-z_b(y)|^2+(t_a(x)+t_b(y))^2
            =\frac{|x-y|^2+w(x)w(y)\sinh^2(a+b)}{d_a(x)d_b(y)} .
$$
故有 (2)。允许 $a=0$ 或 $b=0$，按高度极限传递。当 $s=a+b>0$ 给定，右端取 $a,b>0$ 为连续核。在任意两枚紧支窗的矩形支撑上，取 $a\in[0,s]$ 的有限细网，按网点的最小值分片，或先在 $x,y$ 的有限网格上按片心选最小的分拆，再对每片的窗分别使用 (2)。矩形指示可按面积二次范数逼近，因固定支撑内磁二点可积。按一致连续性送网距到零，即把右边核换成 $\min_{0\le a\le s}$ 后的核。

(2) 的分母有严格损失。已有尺度律、$K(r)=r^{-2\Delta}$ 时，[磁点本征 (5)](../../20261211-scale-rigidity/lacunary/pole.md)给 $W_s$ 被积算子为 $2\Delta\,t_s u_{t_s}^{z_s}$。在 (3) 中先乘入 $d_s(x)^{-\Delta}$ 就将右端消去，故真正的热流核是 (2) 中将分母换为一所得的核。未证明一般切线也有这个精确式。
