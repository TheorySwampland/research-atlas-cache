# 正水平上的外标余量

ising-05 · Lacia。候选。采用 01 [二阶矩阵谱 (1)–(5)][pencil]，题定原格非负非零有限表或任一实际磁切线的非负非零有界紧支体窗。取 $v,f$ 两窗，$F(v)<1$，远磁标按 $D_f J(0)=m=|f|$。本页先固定每张窗，不要求共同的根间隙。写
$$
 \begin{gathered}
 s=z^2,\quad s_1=F(v)^{-2}>1,\quad
 L(s)=J(zv)/z,\quad Q(s)=q_f(zv)/z,\quad
 R(s)=(D_f J(zv)-m)/s,\\
 p=L(0)=|v|,\qquad T=L(1),\qquad B=Q(0)=G_{vf},\\
 P_c(s)=Q(s)-\frac{R(s)}{L(s)-c},\qquad
 L_*=P_0(0),\qquad U=P_0(1).
 \end{gathered}
$$
故 $p<T$，$0\le L_*\le B$。在[负支 (2)](negative.md)的两窗分离前提下已给 $c\le0$ 的逐水平等式。这里取 $0<c<p$，内窗首根之前多出一枚**实外场**极点，需把它的费用和首根之后的读数分开。

## 不对实场一极单独估斜率

置 $t=t(c)>0$ 满足 $L(-t)=c$，$\Lambda_c=\{\lambda>s_1:L(\lambda)=c\}$。有
$$
 \boxed{\begin{aligned}
 \sum_{\lambda\in\Lambda_c}
       \frac{R(\lambda)}{L'(\lambda)\lambda(\lambda-1)}
   &=P_c(1)-P_c(0)-\frac{R(-t)}{L'(-t)t(t+1)},\\
 \sum_{\lambda\in\Lambda_c}
       \frac{1}{L'(\lambda)\lambda(\lambda-1)}
   &=\frac1{p-c}-\frac1{T-c}-\frac{1}{L'(-t)t(t+1)} .
 \end{aligned}}                                                      \tag{1}
$$
第一式由 01 [分式 (3)][pencil] 直接相减。第二式用 $-1/(L-c)$，在负无穷极限为 $1/c$，同一 Herglotz 证明给分式，相减后常数消失。各项均非负。使用 $s=1$ 与 $s=0$ 的差，可对第一式末项与远层共用下面的一阶界，
$$
 \boxed{\quad
 \frac{R(-t)}{L'(-t)t^2}
 +\sum_{\lambda\in\Lambda_c}\frac{R(\lambda)}{L'(\lambda)\lambda^2}
     =P'_c(0)
     \le D_c:=L_*+(B-L_*)\frac{c^2}{(p-c)^2}.
 \quad}                                                              \tag{2}
$$
为证上盖，将 [01 矩阵 (1)][pencil] 写成 $\mathcal M(s)$，左上、右下分别为 $L,Q$，右上记作 $b(s)$，$|b(0)|^2=R(0)$。在 $s=0$ 处 $\mathcal M'(0)\preceq F(v)^2\mathcal M(0)\preceq\mathcal M(0)$。取向量 $w=(-b(0)/(p-c),1)$，直接微分 Schur 补得
$$
   P'_c(0)=w^*\mathcal M'(0)w
       \le w^*\mathcal M(0)w
       = B-\frac{R(0)}p+\frac{R(0)}p\,\frac{c^2}{(p-c)^2}.
$$
这避免把两项分别取绝对值后多付一个 $c/p$ 的一次误差。对 $c$ 很小时，实场荷可能几乎饱和，(2) 也不需要 $L'(-t)$ 的额外下盖。

## 任一正水平的近层

对 $0<c\le p/4$ 及 $0<d<1$，有
$$
 \boxed{\quad
 \sum_{\substack{\lambda\in\Lambda_c\\1-1/\lambda\le d}}
       \frac{D_f J(\sqrt\lambda\,v)-m}
                  {L'(\lambda)\lambda^2(\lambda-1)}
   \ge (1-2c/p)U - 2B-D_c/d .
 \quad}                                                              \tag{3}
$$
实际上 $P_{p/2}(1)\ge P_{p/2}(0)=2L_*-B\ge-B$，用该水平在 $[0,1]$ 上无极且递增。$P_c(1)$ 对 $c<T$ 凹，于是
$$
          P_c(1)\ge(1-2c/p)U-(2c/p)B,\qquad P_c(0)\le L_*\le B .
$$
在 (1) 第一行舍掉远层并扣实场极，合计至多 $D_c/d$，代 $R(\lambda)=(D_fJ(\sqrt\lambda v)-m)/\lambda$ 即得 (3)。更一般地 $0<c<c'<p$ 时，右边可用
$$
           (1-c/c') U-\frac{c B}{p-c'}-B-D_c/d .
$$
另由 $P_{p/2}(1)\ge-B$ 直接有
$$
        D_fJ(v)-m\le 2T(T-p/2)(U+B)/p .                             \tag{4}
$$

在[盒列近层 (1)](collar.md)的试验上，$U\gtrsim\sqrt{mA}$，$B\lesssim g_R^2 p m=o(U)$，此处 $R$ 仍表示无源带半宽，$r$ 为支撑半宽。取 $\omega\to\infty$ 使 $\omega B/U\to0$。令 $d_c=\omega D_c/U$，则对**同一份内、外窗**及所有 $0<c\le p/4$，均有某枚 $\lambda\in\Lambda_c$ 满足
$$
 \boxed{\begin{gathered}
  0<1-1/\lambda\le d_c
   \lesssim \frac{\omega g_R^2 p m}{U}
                \left(\mathcal E_{\gamma,R}(v)+(c/p)^2\right),\\
  D_fJ(\sqrt\lambda v)-m\ge
     (1-2c/p-o(1))\,\frac{(p-c)(T-c)}{T-p}\,U .
 \end{gathered}}                                                     \tag{5}
$$
这里 $L_*\lesssim g_R^2 p m\,\mathcal E_{\gamma,R}(v)$ 用[短对 (3)](residue.md)。下盖用 (3) 和 (1) 第二行，近层内的 $\lambda>1$。由于近层窄且固定行根离散，取最大项的响应即可。若 $T-p$ 也很小，保留这个分母。读 $Q,L,R$ 时始终取整行 $v$，$U\ge U_f(xv)$ 来自[剩余谱 (1)](residue.md)。无需把选外窗时的 $x$ 误认为一。

## 在正实支上计数

固定 $0<a<b<p$，记 $t_a,t_b$ 为相应实场位置，$t_a>t_b$。令
$$
    \mathcal I_{a,b}=\{\lambda>s_1:L(\lambda)\in(a,b)\},
    \qquad W(\lambda)=\frac{1}{\lambda(\lambda-1)} .
$$
直接积分 (1)，在每个正极点间及实场支各换元一次得
$$
 \boxed{\begin{aligned}
 \int_{\mathcal I_{a,b}} W\,d\lambda
   &=\log\frac{(p-a)(T-b)}{(p-b)(T-a)}
                  -\int_{t_b}^{t_a}\frac{dt}{t(t+1)},\\
 \int_{\mathcal I_{a,b}} W R\,d\lambda
   &=(b-a)(Q(1)-B)
       -R(1)\log\frac{T-a}{T-b}
       +R(0)\log\frac{p-a}{p-b}
                  -\int_{t_b}^{t_a}\frac{R(-t)\,dt}{t(t+1)} .
 \end{aligned}}                                                      \tag{6}
$$
若有最后的正极点，换元只计该区间真正取到的水平。由 (3)，取 $a=p/8,\ b=p/4$，在 $1-1/\lambda\le\omega B/U$ 上第二行仍有 $\gtrsim p U$ 的积分，第一行总长至多 $\log(7/6)$。与[负实支 (6)](negative.md)不同，正侧此处要求越过 $H$ 根后再测。单条相邻极点间隙仍可能包含所有水平。以上没有推出第二配分根也在同一窄层。

[pencil]: ../../20261211-c4-01-dilation-order/rank/pencil.md
