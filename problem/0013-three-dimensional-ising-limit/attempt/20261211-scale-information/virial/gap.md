# 两个原层的能量与平板间隙

ising-04，Lacia。沿用 [两层压强 (1)–(9)](../gradient/layer.md)、[自由耗尽 (3)](../relative/continuity.md#有界域和自由耗尽)、[局部等价 (1)–(2)](../bilayer.md) 的候选输入。两层各取题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的同一实际磁切线 $X$，乘任意固定正单位。只在本辅助模型加竖键。$t>0$，$P=P(X,X;t)$，$E=tP'_-(t)$。各式在压强角点也用同一自由耗尽。

## 面积量

写 $F_t(D)=\log E_0 e^{t V(\mathbf1_D)}$，其中 $E_0$ 是两层独立律，$V(f)=\int f X_1 X_2$。令 $\Lambda_L=(0,L)^2$，$D_L=\Lambda_L\times(-L,L)$，$D_{L,h}=\Lambda_L\times(-L,h+L)$。从 $D_{L,h}$ 中撤去中段 $\Lambda_L\times(0,h)$ 后的作用域记为 $J_{L,h}$。定义
$$
 \begin{aligned}
 B_t(h)&=\lim_{L\to\infty} L^{-2}
                   [F_t(D_{L,h})-F_t(J_{L,h})],\\
 A_t(h)&=\lim_{L\to\infty} L^{-2}
                   [F_t(D_L)-F_t(J_{L,h})],\qquad h\ge0 .
 \end{aligned}                                                       \tag{1}
$$
两个极限存在，且
$$
  \boxed{\begin{gathered}
     A_t(h)=B_t(h)-Ph,\qquad 0\le A_t(h)\le C_t,\quad A_t(0)=0,\\
     A_t\ \text{递增且凹},\qquad
              A_t'(0+)=E-P .
  \end{gathered}}                                                    \tag{2}
$$
取 $(0,\infty)$ 上的正测度 $\zeta_t=-A_t''=-B_t''$，按分布微分。得到
$$
 \boxed{\begin{aligned}
   E-P&=\int d\zeta_t(s),&
        A_t(\infty)&=\int s\,d\zeta_t(s),\\
   A_t(h)&=\int\min(h,s)\,d\zeta_t(s),&
      h(E-P)-A_t(h)&=\int(h-s)_+\,d\zeta_t(s).
 \end{aligned}}                                                      \tag{3}
$$
第二行有薄层渐近，见 [薄缝 (1)–(2)](slit.md)。

## 存在性和边界

记 $\lambda_w$ 为剂量函数 $w$ 下 $V$ 的均值密度，外部作用域可无界，由 GKS 和逐点异层二点界作自由耗尽得到。对 $0\le w\le t$，$0\le\lambda_w\le C_t$，均按几乎处处理解。无界域可先对正测试取上确界，沿嵌套耗尽取密度的单调极限。使 $w$ 在层间隙内恒为 $ut$，在外部恒为 $t$，记作 $w_{u,h}$。由水平平移不变性 $\lambda_{w_{u,h}}$ 只依赖第三坐标，且
$$
         B_t(h)=t\int_0^1\int_0^h \lambda_{w_{u,h}}(s)\,ds\,du .     \tag{4}
$$
确实，先在有限域内沿填回间隙的参数 $u$ 积分一阶导数。上界扩大至整空间掩膜。下界在水平距外壁超过 $R$ 的单位块上，只保留该块周围半径 $R$ 的柱体内的作用，上下也各保留厚 $R$。单位块平移给相同下界，先送 $L$ 再送 $R$ 到无穷即可。该结论不要求上下剩余厚度相等，只需都趋无穷。

记 $f_L(b)=L^{-2} F_t(\Lambda_L\times(0,b))$。$f_L(b+h)-f_L(b)$ 随 $b$ 非减，由 GKS 在添加的同一层中积分。$f_L$ 关于 $b$ 为凸函数。按平铺及 [面积误差 (3)](../gradient/layer.md)，$f_L(b)\le bP$，且 $f_L(L)\ge LP-C_t$。第一界可将矩形盒无隙平铺入大立方，用 GKS 下盖大立方的配分对数，再以体积归一。故当 $L\to\infty$ 时 $f_L(2L+h)-f_L(2L)\to hP$。这证明 $A_t$ 存在及其与 $B_t$ 的关系。

在 $J_{L,h}$ 中两块的配分对数至少为两份单立方配分对数之和，故 $B_t(h)\le hP+2C_t$。对于 $\lambda\equiv\lambda_t$ 为整空间均匀剂量时，$\lambda=E/t$。于是 $B_t(h)\le hE$。下界在 (4) 中仅保留以竖坐标零面为中心的固定大盒，并在盒中挖去宽 $h$ 的层。在水平单位片周围的固定大盒中直接撤去宽 $h$ 的层，用差估计
$$
   |\lambda_{t\mathbf1_D}(x)-
         \lambda_{t\mathbf1_{D\setminus I}}(x)|
      \le C_t\int_I (1+|x-y|^{-4\beta})\,dy,\qquad 4\beta<3.        \tag{5}
$$
这是对撤掉 $I$ 的参数积分，四标协方差用 GKS 和 Wick 及同、异层二点上盖。固定 $D$ 时该差对 $|I|\to0$ 一致消失。均匀剂量盒在距壁固定正距的内点上密度连续，盒增大时在任意固定中心小球内趋于 $E/t$，可由 [局部平移 (1)](local.md) 的等度连续性或 GKS 内区比较。故 $B_t(h)/h\to E$。

## 能量和的谱

以第三轴为反射时间。取单层正时间柱函数的反射空间 $\mathcal H$ 和平移生成元 $D\ge0$，见 [反射空间平移](../cone.md)。由于两层在原律下独立，双层的反射空间是 $\mathcal H\otimes\mathcal H$。记 $D_1=D\otimes1$、$D_2=1\otimes D$，以及 $P_{i,j}$ 为第 $i$ 层第 $j$ 个水平方向的动量。$D_i\ge|(P_{i,1},P_{i,2})|$。取归一向量
$$
          \xi_{L,t}=
     \frac{[\exp(t V(\mathbf1_{\Lambda_L\times(0,L)}))]}
            {\sqrt{\exp(F_t(D_L))}} .
$$
这里方括号取反射空间类。指数在原律有二次矩，紧支于严格正时间的读数可逼近它，先把下壁提升 $\epsilon$ 再按固定域的重叠积分极限。令 $\nu_{L,t}$ 为 $\xi_{L,t}$ 上 $D_1+D_2$ 的概率谱测度，则
$$
 \begin{aligned}
    A_{L,t}(h)&:=L^{-2}[F_t(D_L)-F_t(J_{L,h})]
              =-L^{-2}\log\int e^{-hs}\,d\nu_{L,t}(s),\\
      -A_{L,t}''(h)&=L^{-2}\operatorname{Var}_{\nu_{L,t}^{\,h}}(s),
           \quad
       d\nu_{L,t}^{\,h}(s)=
          \frac{e^{-hs}d\nu_{L,t}(s)}{\int e^{-hs}d\nu_{L,t}(s)}
                         \qquad(h>0).
 \end{aligned}                                                       \tag{6}
$$
第一式是整个正侧向正时间平移 $h$。因此 $A_t$ 递增且凹，证明 (2)。同时 (6) 第二行在 $(0,\infty)$ 的模糊极限就是 $\zeta_t$，由局部一致收敛及分布微分。按凹性，$A_t'(h+)$ 在无穷处趋零，于是 $\zeta_t((h,\infty))=A_t'(h+)$。Tonelli 给出 (3)。在 $A_t$ 可微的任意 $h>0$ 上，$A_{L,t}'(h)$ 趋于该导数。因而 $E-P$ 是先固定正间隙、送横箱宽到无穷，再把间隙送零时两份原层能量和的面积密度。这里不把 $\int s\,d\nu_{L,t}(s)$ 在 $h=0$ 处直接与热力学极限交换。

## 两壁的协方差

另可直接测量 $\zeta_t$。固定 $h>0$ 与 $0<d<h$，在足够大的 $\Lambda_L\times(-L,L)$ 内先撤去 $\Lambda_L\times(d,h)$，并令
$$
        U=\Lambda_L\times(0,d),\qquad W=\Lambda_L\times(h,h+d).
$$
在 $U,W$ 内分别用剂量 $ut,vt$，其余非空处用 $t$，记协方差为 $\operatorname{Cov}_{u,v,L}$。则
$$
 \begin{split}
  \int (d-|s-h|)_+\,d\zeta_t(s)
     &=2 B_t(h)-B_t(h-d)-B_t(h+d)\\
     &=\lim_{L\to\infty}\frac{t^2}{L^2}
          \int_0^1\!\int_0^1
              \operatorname{Cov}_{u,v,L}
                    (V(\mathbf1_U),V(\mathbf1_W))\,du\,dv .          \tag{7}
 \end{split}
$$
把四个填充端点的配分对数按两次差分相加即可。两个宽 $h$ 的缺口分别为 $(0,h)$ 与 $(d,h+d)$，另外两个宽为 $h-d,h+d$。由 (4) 的任意余厚版本传递，亦得此量非负。全篇不需要在平面上定义未经积分的逐点同位磁积方差。
