# 实际切线上的一致严格亏量

本端 ising-c4-01。候选。使用[最佳斜率稿 (1)、(5)、(7)–(9)][sharp]与[任意窗打包 (1)–(3)][pack]。下盖遍历所有实际切线、所有非零非负 Schwartz 窗和所有正场单位。第一根与方差之间也有统一的严格余量。这里的常数依赖模型，不给数值优化。

## 斜率

写 $U=X(f)$，$K(t)=\log E e^{tU}$，$V=K''(0)$，$h(x)=\tanh(x)/x$，$R(x)=\operatorname{sech}^2x$。任意固定紧区间 $I\Subset(0,\infty)$ 有 $\delta_I>0$ 使
$$
     \boxed{\quad
       \frac{K'(t)}{t V}=h(x),\quad x\in I,\quad t>0
                \quad\Longrightarrow\quad
       \frac{K''(t)}{V}\ge R(x)+\delta_I .
         \quad}                                                     \tag{1}
$$
特别地[半响应方差 (1)][half]的所有实际切线读数都有
$$
          \frac{K''(t_*)}{V}
            \ge \operatorname{sech}^2 a_*+\delta_*,\qquad
                    \tanh a_*=a_*/2,\quad a_*>0,\quad\delta_*>0 .  \tag{2}
$$
在原格有限支撑窗上，若 $t\max_i f_i$ 小于仅依赖 $I$ 和模型的正常数，也有 (1)。

令 $W=(t/x)U$，$V_W=E W^2$，$P(s)=\log E e^{s W}$，$m=P'$。则 $m(x)/(x V_W)=h(x)$。以 $\mathscr D_x$ 表[最佳斜率稿][sharp]中的切线型，$H_s(z)=F(z+s)-F(z-s)$，$F(z)=z\coth z$。由该稿 (5)、(7)，
$$
 \frac{K''(t)}V-R(x)
   =\frac{\mathscr D_x m}{V_W}
   \ \ge\ \frac1{\pi^2 V_W}\int_1^\infty
             (\mathscr D_x H_s)\,[\Re m(s+i\pi)-m(s)]\,ds .        \tag{3}
$$
$\mathscr D_x H_s$ 在 $x\in I,s\ge1$ 有共同正下界。确实有限 $s$ 用严格正和连续性，$s\to\infty$ 时一致趋于 $2(1-A+B)$。按该稿 (9)，$1-A+B=(U_0-C)r'(X_0)>0$，这里 $U_0,C,X_0,r$ 对应该稿的 $U,C,X_0,r$。严格正性也可直接由
$$
           r'(w)=\frac{\int a(v)^2\,dv}{(\int a(v)\,dv)^2}-1>0
$$
得到。

对任意 $s>0$ 有
$$
        \partial_s\log |E_s e^{i\pi W}|=\Re m(s+i\pi)-m(s),
$$
其中 $E_s$ 为 $e^{sW}$ 的归一倾斜。$s\to\infty$ 时 $P''(s)\le P'(s)/s\to0$，由 GHS 和亚二次增长，原格有限表由有界性。故 $E_s e^{i\pi(W-E_s W)}\to1$，上式从一到无穷的积分恰为 $-\log|E_1e^{i\pi W}|$。应用[打包稿 (1)][pack]，这至少为 $c P'(1)$。又
$$
            P'(1)\ge \min(1,1/x)\, P'(x)
                      =\min(1,x)\,h(x)V_W
$$
由 $P'$ 非减且凹。代回 (3) 即得 (1)。注意使用的是相移余量的整个实半轴积分，未试图对每一个实剂量都给出相移差的共同正下界。

## 第一根的方差份额

令 $y$ 是 $U$ 的首个正特征根，$F_1(f)=1/y$。另有模型常数 $\epsilon>0$，
$$
         \boxed{\quad
             \frac{2F_1(f)^2}{V}\le \frac8{\pi^2}-\epsilon .
             \quad}                                                 \tag{4}
$$
对原格有限表，$y\max_i f_i$ 充分小时同样成立。证明令 $Y=y U$。存在绝对常数 $c_0>0$ 使
$$
         G(z)=\cos z-\frac\pi4+\frac{z^2}{\pi}
                      \ge c_0 (|z|-\pi/2)^2,\qquad z\in\mathbb R .
$$
事实上 $G$ 偶，在 $(0,\pi/2)$ 由 $\sin z>2z/\pi$ 严格下降，往后严格上升，且 $G(\pi/2)=0,G''(\pi/2)=2/\pi$。无穷远比值有正下界。由于 $E\cos Y=0$，
$$
         E Y^2-\pi^2/4
            \ge \pi c_0 E(|Y|-\pi/2)^2
            \ge (\pi c_0/2)(1+E\cos(2Y)).
$$
最后利用 $1+\cos(2z)\le2(|z|-\pi/2)^2$。按[打包稿 (1)][pack]的零倾斜版与 $E Y^2\ge\pi^2/4$，
$$
             |E e^{2iY}|\le \exp(-c\log E e^Y)
                    \le (1+\pi^2/8)^{-c}<1 .
$$
于是左侧有共同正下界，等价于 (4)。

## 对全部实际窗的一阶意义

(1) 给 $a(t)=h^{-1}(K'(t)/(tV))$ 的局部严格变化率
$$
       -\frac{d}{d\log t}\log\frac{a(t)}{t}
                \ge\frac{\delta_I}{h(a(t))-R(a(t))}
                                      \qquad(a(t)\in I).
$$
这里只在 $I$ 远离零和无穷时主张同一余量。(4) 是第一根同窗两腿的份额，尚未因此把第一根关于任意另一枚方向窗的导数也改进同样多。

[sharp]: sharp.md
[pack]: packing.md
[half]: half.md
