# 局部法向得分和同面协方差

**ising-05，条件证明。** 固定任一实际磁切线。采用[板内响应 (1)–(4)](../information/strip.md)、[有限变分 (1)–(2)](../information/hessian.md)、[同面变化 (1)–(5)](../information/side.md)、[真实小孔取导 (2)](tilt.md)、[板厚变化 (1)](../information/gap.md)、[随机测度 (1)–(5)](../energy/measure.md)及其输入。$t>0$，$\xi,\eta$ 为高度零与 $t$ 的真面。$f,g$ 为光滑实紧支面权。用[逐底面稿](fisher.md)的随机量 $G_t,K_t,k,\alpha=\alpha_t,M=M_0$，$K(t,z)=K_X(t,z)$、$H(t,z)$ 和 $J(t)=\int K(t,z)\,d^2z$ 为[二阶位置矩稿](../information/virial.md)的确定量。此页暂以 $J=-D'/2$ 的光滑版本计算零阶局部项，后文说明逐点识别。

## 结论

用有限局部分类 $Y$ 读取 $\eta$。令 $p_c=\Pr(Y=c\mid\xi)$，删去零概率类。在实际联合律上置
$$
        W_f^{0,Y}=\sum_c\mathbf1_{\{Y=c\}}\frac{L_f p_c}{p_c},
  \qquad V_f^{0,Y}=\int f(x)\alpha_x(Y)^2\,M(dx)
$$
其中 $\alpha_x(Y)$ 是给出 $\xi,Y$ 的单端相对响应。$L_f$ 为底面法向非负号生成元。$W_f^{0,Y}$ 称为得分，正号相当于缩小间距。

存在 $W_f^0\in L^2(\xi,\eta)$，每个分类的得分恰是 $E[W_f^0\mid\xi,Y]$。增细局部分类以穷尽顶面时，
$$
     W_f^{0,Y}\longrightarrow W_f^0\quad(L^2),\qquad
     V_f^{0,Y}\longrightarrow V_f^0
         :=\int f(x)\alpha_x^2\,M(dx)\quad(L^q,\ 1\le q<\infty).
$$
记 $\Delta f=f(x)-f(y)$，定义
$$
 R(t,y-x)\,d^2x\,d^2y
       =E[\alpha_x\alpha_y(G_t(x,y)-k(x,y))M(dx)M(dy)] .
$$
则 $R(t,\cdot)$ 绝对可积，且
$$
 \boxed{\begin{aligned}
 E[V_f^0 W_g^0]&=2\iint f(x)g(y)R(t,y-x)\,d^2x\,d^2y,\\
 E[W_f^0 W_g^0]&=F(t)\int f g\,d^2x
     -\tfrac12\iint\Delta f\,\Delta g\,(H-R)(t,y-x)\,d^2x\,d^2y,\\
 F(t)&=J(t)-\int R(t,z)\,d^2z .
 \end{aligned}}                                                     \tag{1}
$$
$H-R$ 在远处有指数上盖。两端交换所得 $W^t,V^t$ 亦满足同一式。

任一有界局部顶面读数 $B$ 和有界底面读数 $C$ 满足
$$
              E[W_f^0 C B]=E[C L_f u_B].
                                                                    \tag{2}
$$
特别 $E[W_f^0\mid\xi]=E[W_f^0\mid\eta]=0$。给定 $0<s<t$ 的中面 $\rho$，用 $W_f^{0,s}$ 记两面 $\xi,\rho$ 之间的同一得分，则
$$
                    W_f^0=E[W_f^{0,s}\mid\xi,\eta].
                                                                    \tag{3}
$$
这些等式只需有限分类密度，无需两无限面联合律相对边际积具有密度。

## 混合矩的近处和远处

先取 $t=1$。在给定 $\xi,Y$ 的有限分类版中，$G_t-k$ 换为同面变化稿的 $h_{xy}$。记所得有号测度为 $\mathcal R_Y$。在紧片内 $r=|x-y|\ll1$ 时有
$$
              |\mathcal R_Y|(dx\,dy)
                  \le C r^{-3+p}\,d^2x\,d^2y,\qquad p>1 .            \tag{4}
$$
这里 $p$ 是[严格壁臂](../../20261211-conformal-locality/surface/arm.md)的指数，可减小到 $p<3/2$。按同面变化稿 (5) 在原格保持两份宽度 $i,j\ll r$，两近端振幅 $U,V$，共同远段 $D$。分母 $w_i,w_j$ 各与 $UD,VD$ 可比，$|\alpha_i|,|\alpha_j|\lesssim1$，$|h_{ij}|\lesssim D^{-1}$。乘回两份测度近似量，绝对值期望至多
$$
     C d(i)d(j)E[U^2 V^2 D^3]\le C r^{p-3}
$$
因为 $D\lesssim r^p$，两次幂的估计见同面变化稿 (5) 后。固定 $r$ 离零先按该稿的有限宽传递再用紧集位置分割，得 (4)。任一远离对角的紧集有统一确定上盖，且核随分类穷尽弱收敛，按[有限变分稿末节](../information/hessian.md)逐位置处理 $\alpha$ 和 $h$ 的联合极限。$M$ 无原子，由[随机测度 (5)](../energy/measure.md)的二点质量上盖可得，故不另加对角。由平移旋转及参考单位抵消，整面极限密度只读 $r$。

整面时，用 $E[\alpha_x\alpha_y\mid\xi]=k-E[G_t(x,y)\mid\xi]$，从而
$$
   (H-R)(t,y-x)\,d^2x\,d^2y
      = E[G_t(x,y)(G_t(x,y)-k(x,y)-\alpha_x\alpha_y)M(dx)M(dy)] .
                                                                    \tag{5}
$$
$t=1,\ r\ge1$ 时各端用各自平移的磁窗作单位。$G_t$ 受 $C e^{-cr}$ 上盖，$k,\alpha$ 一致有界。两个小窗振幅二次矩和分离片相对表给 $E[M(dx)M(dy)]\le C\,d^2x\,d^2y$，也可用同面变化稿远处的有限宽证明。故 (5) 在此范围至多 $C e^{-cr}$，而 $|H|\lesssim r^{-6}$。结合 (4)，一般尺度得到
$$
 \begin{aligned}
       |R(t,z)|&\le C t^{-6}
           \begin{cases}
                (|z|/t)^{-3+p},& |z|\le t,\\
                (|z|/t)^{-6},&|z|>t ,
           \end{cases}\\
       |H-R|(t,z)&\le C t^{-6} e^{-c|z|/t}\qquad(|z|\ge t).
 \end{aligned}                                                      \tag{6}
$$

## 得分鞅的构造

对较粗分类按 $p_c$ 加权合并，$L_f$ 的线性给得分的条件期望等式。由[链式作用 (3)](log.md)及有限变分稿 (2)，
$$
 \begin{aligned}
 E[V_f^{0,Y} W_g^{0,Y}]&=2\iint f(x)g(y)\mathcal R_Y(dx\,dy),\\
 \mathcal B_Y(f,g)&=2 E[W_f^{0,Y}W_g^{0,Y}]
                            +E[V_f^{0,Y} W_g^{0,Y}].
 \end{aligned}                                                     \tag{7}
$$
先增细至一个固定真面方片，再扩大到整面。第一行按 (4) 及分离极限收敛。按同面变化稿 (3) 和真实小孔取导 (2)，第二行左边趋于
$$
        -D'(t)\int f g\,d^2x-\iint \Delta f\,\Delta g\,
                                       H(t,y-x)\,d^2x\,d^2y .
$$
对 $f=g$ 保留任一固定方片时，第二行左边亦有有限极限，由[真实小孔稿 (5)、(9)](tilt.md)的固定片微分收敛。因此得分二次矩先在片内受控，极限给片上 $L^2$ 鞅终值。任意同片有限分类都是该终值的投影，因可把原分类列与所给固定分类取共同细分，(7) 的极限不变，而投影到原分类的极限已取到完整二次矩。不同方片之间再用该投影性质，得到整面 $L^2$ 终值。由有界性和共同位置模，$V_f^{0,Y}$ 的各有限阶极限通过固定位置网格、有限宽度的条件鞅收敛及 $M$ 的总质量高矩得到。故 (7) 给 (1)，其中把 $\iint f(x)g(y)R$ 对称化一次。

式 (2) 对指示读数是所得投影性质，对有界局部读数以一致逼近即可，由[远读数 (2)](log.md)传递 $L_f$。第二个零条件期望用 $E L_f u_B=0$。对 (3)，将 $B$ 先在中面预测为 $b(\rho)$。若其支撑无界，取等上盖的局部函数作二次逼近，沿[远读数 (2)](log.md)传递 $L_f u_b$。按真面 Markov 性 $u_b=u_B$，而给定 $\rho$ 后 $B$ 与 $(\xi,\rho)$ 的函数条件独立。故右侧与 $CB$ 的配对同 (2)，即得所述投影。

最后，$J(t)=\int K(t,z)\,d^2z$ 在每个厚度可取连续版。对此不必只用板厚稿 (1) 的几乎处处式。用[二阶位置矩 (2)](../information/virial.md)第一行对 $z$ 的任一紧支光滑测试，其中水平线性因子 $z_a$ 可在远离 $z=0$ 的局部除去。该证明对有限正宽度给相同的一致高度导数界，故极限在该区连续。由板内响应 (1) 的原点和远处一致积分界，$J$ 亦连续。于是 $-D'/2=J$ 逐点成立。
