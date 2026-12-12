# 角向生成元的正标记传递及同谱底

使用[一次转动 (1)–(3)](regular.md)、[角向半群 (2)、(8)](generator.md)、[椭圆变速 (1)–(5)](elliptic.md)及各自候选输入。$w(y)=\operatorname{dist}(y,\ell)$，为简便取 $w=|y_1|$。$L=L_\ell$，$K_s=\Pi_P U_s$ 是实际旋转再投回原面。记 $D$ 为真面法向梯度，$\mathscr H=L^2(\mu)$、$\mu=\pi(d\xi)M(dy)$。$\mathcal C$ 为有界正高度紧支预测所生成的代数。

## 结论

在 $\mathcal C$ 上 $E_\ell=\sqrt w D$ 的闭包仍记为 $E_\ell$。它满足 $E_\ell^*E_\ell=L$，且
$$
 \boxed{\quad
 \operatorname{Dom}\sqrt L\cap\operatorname{Dom}\sqrt A
   =\left\{F\in\operatorname{Dom}\sqrt A:
                           \int w |D F|^2d\mu<\infty\right\}.
       \quad}                                                        \tag{1}
$$
右侧上仍有 $E_\ell F=\sqrt w D F$。这里 $A$ 是法向非负生成元。

在整份 $\mathscr H$ 上存在非负自伴 $K^{(\ell)}$，其半群保持非负，并有
$$
 \boxed{\quad
       e^{-s K^{(\ell)}} E_\ell F=E_\ell e^{-s L}F,\qquad
       \inf\operatorname{spec} K^{(\ell)}
                      =\inf\operatorname{spec}(L|_{1^\perp})
                      =\lambda_X>0 .
       \quad}                                                        \tag{2}
$$
第一式对 $F\in\operatorname{Dom}\sqrt L$。特别对任意 c4-07 标记测试 $v$，其位置支撑紧且与轴有正距，
$$
 \boxed{\quad
      \lambda_X\int w(y)|v_y|^2d\mu
       \le \|\delta(wv)\|_2^2
          +\tfrac12 E\iint w(y)w(z)|d v(y,z)|^2 M(dy)M(dz).
          \quad}                                                     \tag{3}
$$
$\delta=D^*$，$d$ 为 c4-07 的反对称微分。证明构造整空间的一个保正扩张，不预设在真实梯度的正交补上有唯一选择。

## 有限能的逆向包含

闭包和 $E_\ell^* E_\ell=L$ 来自[型核 (2)](regular.md)。若 $F$ 同时具备有限角向型和有限法向型，在前者以 $\mathcal C$ 逼近，测试任意支在离轴紧片内的标记代数元素 $v$。$\sqrt w v\in\operatorname{Dom}\delta$，故
$$
     \langle E_\ell F,v\rangle
        =\langle F,\delta(\sqrt w v)\rangle
        =\langle D F,\sqrt w v\rangle .
$$
这类测试逐片稠密，且直线的 $\mu$ 质量为零，由平均标记光滑成立。得到 (1) 的正向包含和梯度识别。

反过来令 $F$ 在右侧，$Q_w(F)=\int w|D F|^2d\mu$。对任意 $G\in L^2(\pi)$ 和 $0<a<b$ 充分小，有
$$
  |\langle F,(K_b-K_a)G\rangle|
         \le C Q_w(F)^{1/2} \int_a^b
              t^{-1/2}\big(\|G\|^2-\|K_tG\|^2\big)^{1/2}dt .          \tag{4}
$$
先取 $G$ 是正负半面各自远离交线的光滑有界磁柱函数的有限张量和。沿用[一次转动稿](regular.md)的 $b_+(t),b_-(t)$，有
$$
             \partial_t K_t G
                     =-\delta\big(y_1(b_+(t)-b_-(t))\big).           \tag{5}
$$
确实上方读数按刚体旋转速度 $(\dot x_1,\dot z)=(-z,x_1)$ 给 $-L_{y_1}$，下方反射后的读数给相反号。对每个两因子乘积使用链式法则，两份交叉梯度项恰相消。可先用固定足够薄的光滑体层替代两侧磁窗，令该厚度相对于 $a$ 及支撑离轴距离充分小，使所有 $a\le t\le b$ 都有高度余量且 $|z|\asymp t |x_1|$。这时刚体微分按 t13t [贴面通量末节](../../../20261211-conformal-locality/choice/comparison/flux.md)直接用于光滑体柱函数。散度公式每个乘子只涉及正高度有界读数，权的一次增长按[通量 (1)、(5)](flux.md)截断传递。与 $F$ 配对后，用一次转动稿 (3) 给两份梯度的 $w$ 加权二次上盖。该上盖在薄层上同样成立，右边用薄层变量及其预测的范数差。积分后再送厚度趋零即得 (4)。故无须预设锐面上的原始转动读数本身有强角导数。按二次稠密性和支配收敛即可对一般 $G$ 使用。

取 $G=F$，置 $u(t)=\langle F,(I-K_t)F\rangle\ge0$。范数差 $\|F\|^2-\|K_t F\|^2\le 2 u(t)$。因此 $u$ 局部绝对连续，几乎处处满足
$$
                   |u'(t)|\le C Q_w(F)^{1/2} t^{-1/2}\sqrt{u(t)} .
$$
对 $\sqrt{u(t)+\epsilon}$ 积分，以 $u(0)=0$ 送下端和 $\epsilon$ 趋零，得 $u(t)\le C t Q_w(F)$。角向半群 (8) 说明 $F\in\operatorname{Dom}\sqrt L$，再用正向的梯度识别即得精确相等。这一步不需要先证 $\mathcal C$ 在 $L$ 的算子图范数稠密。

## 椭圆权的两次极限

取 $f_{R,\epsilon}=\epsilon+\min(w,R)$。对固定 $\epsilon>0$ 令 $R\uparrow\infty$，则
$$
           L_{f_{R,\epsilon}}\longrightarrow L^{(\epsilon)},\qquad
      q_{L^{(\epsilon)}}=q_L+\epsilon q_A
        \quad\text{于 }\operatorname{Dom}\sqrt L\cap\operatorname{Dom}\sqrt A.
$$
收敛取强预解式，来自递增型及 (1)。再令 $\epsilon\downarrow0$，强预解式极限为 $L$，因为相交域含 $L$ 的型核 $\mathcal C$。两步也可直接在 $\|u-g\|_2^2+q(u)$ 的极小化中证明。第一步按各级固定上盖对弱极限取下界再上确界；第二步用 $q\ge q_L$ 和固定核测试逼近极小值。两步都由极小性和范数平方的严格凸性得到强收敛。

可在可数稠密集上用 $(1+L_f)^{-1}$ 对角选定 $R_n\uparrow\infty$、$\epsilon_n\downarrow0$，使 $A_n=L_{f_n}$ 整列强预解收敛于 $L$，$f_n=f_{R_n,\epsilon_n}$。写 $E_n=\sqrt{f_n}D$，则对任意 $t>0$、$F\in L^2(\pi)$，
$$
        E_n e^{-t A_n}F\longrightarrow E_\ell e^{-tL}F
                                      \quad\text{于 }\mathscr H .       \tag{6}
$$
范数由谱函数 $x e^{-2tx}$ 传递。弱极限仍用离轴紧片测试 $v$。因在其支撑邻域 $\sqrt{f_n}\to\sqrt w$ 且带一阶导数局部一致，$\delta(\sqrt{f_n}v)\to\delta(\sqrt w v)$ 在二次空间。可在该紧片邻域作共同截断并按[椭圆变速稿的乘法上盖](elliptic.md)处理。$E_\ell$ 与此测试的配对由闭包给出。故弱收敛与范数收敛同时成立。此外对 $F\in\mathcal C$ 有 $E_nF\to E_\ell F$，直接用 (1) 和支配收敛。

## 在同一标记空间上恢复半群

以 $v\mapsto\sqrt{f_n}v$ 将[椭圆标记算子 (1)](elliptic.md)从 $L^2(f_n\mu)$ 酉搬到 $\mathscr H$，记其非负自伴像为 $H_n$。记 $S_n(t)=e^{-tH_n}$。它们保持非负。对所有 $t=2^{-j}$，$j\ge0$，可取共同子列令 $S_n(t)$ 弱算子收敛到 $T_t$，因为 $\mathscr H$ 可分。由 (6) 和椭圆交织，$T_t E_\ell F=E_\ell e^{-tL}F$ 先在 $\mathcal C$，再在整个角向型域成立。$T_t$ 自伴，故梯度闭空间及其正交补均约化它。

不直接把两份弱极限相乘。由谱演算，$t^{-1}(I-S_n(t))$ 在 $t\downarrow0$ 时按型序非减，故极限也有此性。令
$$
               \mathfrak b(v)=\sup_{t=2^{-j},\ j\ge0}
                          t^{-1}\langle v,(I-T_t)v\rangle .
$$
这是非负闭型，平行四边形等式由单调极限保留。定义域稠密。确实取离轴紧支的标记测试 $v$，$\sqrt{f_n}v\to\sqrt w v$，并且
$$
 \begin{split}
    \mathfrak b(\sqrt w v)
     &\le \liminf_n \|\sqrt{H_n}(\sqrt{f_n}v)\|^2\ \ \text{沿所取子列}\\
     &=\|\delta(wv)\|^2
                  +\tfrac12 E\iint w(y)w(z)|d v(y,z)|^2 M_y M_z .
 \end{split}                                                            \tag{7}
$$
第一步先对每一固定 $t$ 比较，再取上确界。第二步用 $\delta(f_n v)\to\delta(wv)$，且 $d v$ 在两端均离开固定紧集后为零；一端在远处时，$D_z$ 作用于有界预测光滑系数有统一上盖，$c_H$ 的分离部分用[全平面尾 (1)](../../../20261211-ising-c4-07-radial-comparison/shell/tail.md)，允许一次远权。其余由固定紧集上的型域性得支配。$M_y,M_z$ 为同一记录上的 $M(dy),M(dz)$。这些 $\sqrt w v$ 在 $\mathscr H$ 稠密。

取 $K^{(\ell)}$ 为 $\mathfrak b$ 的算子。因 $T_t$ 保正，$\mathfrak b(|v|)\le\mathfrak b(v)$，故该算子半群保正。由 $E_\ell^* E_\ell=L$ 的极分解，$T_t$ 在梯度闭空间上的作用与 $e^{-tL}|_{1^\perp}$ 酉等价。$\mathfrak b$ 在其上的限制恰给 $L|_{1^\perp}$ 的型，正交补仍然约化。因此 (2) 的交织式成立。

## 谱底及角向熵

固定正参考窗 $H$，$E_\ell u_H=\sqrt w$ 在 $\mu$ 下几乎处处严格正，同时它在梯度闭空间中。故对任意 $|v|\le C\sqrt w$，
$$
         \|e^{-t K^{(\ell)}}v\|
             \le C\|e^{-t K^{(\ell)}}\sqrt w\|
             \le C e^{-t\lambda_X}\|\sqrt w\| .
$$
谱定理遂使 $v$ 在 $[0,\lambda_X)$ 的投影为零。这类 $v$ 稠密，所以整个空间的谱底不低于 $\lambda_X$。梯度闭空间上的等价给等号。由 (7) 得 (3)。

若 $U,V,W\in\operatorname{Dom}\sqrt L$ 满足 $E_\ell U,E_\ell W\ge0$ 及 $|E_\ell V|\le C E_\ell U$，记
$$
     a_t=E_\ell e^{-(T-t)L}U,\quad
     b_t=E_\ell e^{-(T-t)L}V,\quad
     c_t=E_\ell e^{-tL}W .
$$
则对连续凸 $\Phi$，
$$
                       \int c_t a_t\,\Phi(b_t/a_t)\,d\mu
                          \quad (0\le t\le T)
             \quad\text{非减}.                                         \tag{8}
$$
零分母处置零。证明与[椭圆变速 (5)](elliptic.md)相同。这里的时间是反复作真面投影的极限角度；有限角度一次投影的 $K_s$ 本身未被当作半群。
