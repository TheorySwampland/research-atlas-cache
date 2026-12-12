# 左右楔双代表上的大推进误差

采用 05 [大推进 (1)–(3)](../../../20261211-ising-c4-05/boost/limit.md)、[真空势 (2)、(7)–(8)](../../../20261211-ising-c4-05/boost/potential.md)、[双楔强极限 (3)–(7)](../../../20261211-ising-c4-05/boost/strong.md)、[远面投影 (3)–(4)](../../../20261211-ising-c4-05/evolution/sparse.md#一侧位置窗的有界势残差)和各自候选输入。以下对任意单枚实际切线，不取轨道平均。

记坐标 $(s,x,y)$，$u=(s-x)/\sqrt2,\ v=(s+x)/\sqrt2$。光向动量 $a,b$，正能量 $A=(a+b)/\sqrt2$，推进 $B_\epsilon$ 按 05，$0<\epsilon\le1/2$。采用
$$
      \tau=\sqrt2\epsilon,\quad E_\epsilon=\tau B_\epsilon A B_\epsilon^*
                         = b+\epsilon^2 a,\qquad N_\epsilon=1+E_\epsilon .
$$
固定实光滑紧支 $f(x,y)=\chi(x)c(y)$，$\chi$ 在零的一个邻域恒为一。真面 $L_f=\nabla^*f\nabla$。光面 $H_c=bG_c$，$G_c=\int c(Y+z)\mu(dz)$，$Y$ 为横质心。令 $\psi$ 有平移光滑的左右楔双代表
$$
          \psi=J\Omega=C\Omega,\qquad J\in\mathcal M_+,\quad C\in\mathcal M_- ,
$$
这里取 05 双楔稿 (4) 前的有界代表，各固定阶平移对易子有界。该类向量在 $\operatorname{Dom}\sqrt A$ 中图稠密。

## 结论

在这些固定向量上有
$$
 \boxed{\qquad
  \left\|N_\epsilon^{-1/2}
     \big(\tau B_\epsilon L_f B_\epsilon^*-H_c\big)\psi\right\|
             \le C_{f,\psi}\epsilon\log(2/\epsilon).
 \qquad}                                                            \tag{1}
$$
常数可依赖所取两份代表。要点是双代表允许估计乘法作用在**指定**向量上的范数，避免使用全部输入的乘法型范数。两种误差分开估计如下。

## 各自只用对面代表

写 $u_\epsilon=B_\epsilon^*\psi$。记 $U_{ij}(w,r)$ 为高度 $r$ 的欧氏应力点给定真面的预测，$w=(x,y)$。对任意固定实光滑紧支权 $d$，任意 $0<r<1$，
$$
   \left\| r^2\int d(w) U_{ij}(w,r)\,d^2w\
                              u_\epsilon\right\|\le C_{d,\psi}.       \tag{2}
$$
其中积分后作真面乘法。证明时用 $\Pi_\pm$ 表给定开右、左半面全部真面资料的投影。将 $d$ 分成 $d_\pm=d\mathbf1_{\{\pm x>0\}}$。按 05 远面投影的点壳估计，$\pm x>0$ 时
$$
    \|(1-\Pi_\pm)U_{ij}(w,r)\|_\infty
                     \le C r^{-3}\min(1,(r/|x|)^p),\qquad p>1 .
$$
确实先投到以 $w$ 为中心、半宽 $|x|/2$ 的面片，再作半面投影，至多多一个因子二。乘 $r^2 d_\pm$ 积分，上确界至多 $C_d$，因为沿 $x$ 的最小值积分为 $O(r)$。此部分直接乘 $u_\epsilon$ 即可。

对投影下来的乘子，以正半面为例，令
$$
        V=r^2\Pi_+\int d_+(w)U_{ij}(w,r)\,d^2w .
$$
它对固定 $r$ 有界，属于右楔。$B_\epsilon^* C B_\epsilon$ 仍在左楔，故
$$
    \|V u_\epsilon\|\le \|C\|\|V\Omega\|
               \le \|C\| r^2\left\|\int d_+(w)U_{ij}(w,r)d^2w\right\|
               \le C\|C\|\|d_+\|_2 .
$$
最后可直接用应力真空谱。动量 $\xi$ 处各偏振的范数平方积分由
$C\int \lambda^3e^{-2r\lambda}(d\rho_0+d\rho_2)$ 上盖，
$\lambda=\sqrt{|\xi|^2+m^2}$，两种谱的累计至多线性，故一致至多 $Cr^{-4}$。也可用 05 真空势 (2) 第二式，取 $s=r/4$ 后取真空期望，凭谱下界分离极低频。这里以直接谱估计为准。$d_\pm$ 不需在断点取导数。在负半面改用 $J$ 完成 (2)。

将真空乘法势 $\mathcal U_f$ 按 05 真空势 (8) 分成 $0<r<\epsilon$、$\epsilon\le r\le1$ 和 $r>1$ 三段。中段权是 $r\,dr$，测试为 $\partial_i\partial_j f$，(2) 给 $O_{f,\psi}(\log(1/\epsilon))$。高段直接积分点壳上确界。低段按该稿 (7) 后的积分及极化，
$$
      \left\|(1+\tau A)^{-1/2}
         \mathcal U_f^{<\epsilon}(1+\tau A)^{-1/2}\right\|
              \le C_f(\epsilon/\tau+\sqrt{\epsilon/\tau}) .
$$
而 $\|(1+\tau A)^{1/2}u_\epsilon\|=\|N_\epsilon^{1/2}\psi\|$ 有界。因此
$$
 \boxed{\quad
   \|N_\epsilon^{-1/2}\tau B_\epsilon\mathcal U_f B_\epsilon^*\psi\|
                   \le C_{f,\psi}\epsilon\log(2/\epsilon).
 \quad}                                                              \tag{3}
$$

## 应力项的真空波

完全沿用 05 双楔稿的硬切等式 (4) 和守恒拆项 (5)，将其真空余项 (6) 估得稍细。该稿 $n,k$ 分别为换回后的纵、横动量，$\lambda=\sqrt{n^2+k^2+m^2}$，两份余项的系数分别由
$$
     C_j\epsilon|\widehat c(k)|
          \left[(|n|+|k|)(1+|n|)^{-j}+k^2/(1+|n|)\right]
$$
上盖。此处保留 $N_\epsilon^{-1}=(1+\tau\lambda)^{-1}$，而对 $q=\sqrt{n^2+k^2}>0$ 有
$$
        \int\frac{d\rho(m)}{\lambda(1+\tau\lambda)}
                \le C\big(1+\log^+(1/(\epsilon q))\big).
$$
这是质量线性上盖在 $m\le q$、$q<m<1/\epsilon$、$m>\max(q,1/\epsilon)$ 三段的积分。对 $n,k$ 积分，单位盘内的 $\log^+(1/q)$ 可积，余下的平方权可积。两份余项各自在 $N_\epsilon^{-1/2}$ 后范数至多 $C_f\epsilon\sqrt{\log(2/\epsilon)}$。两份代表在这个对偶图上一致有界。由 05 双楔稿 (7) 同一等式，即得
$$
 \left\|N_\epsilon^{-1/2}
    \big(\tau B_\epsilon T_{00}^M(f,0)B_\epsilon^*
                         -H_c-\epsilon^2 H_c^{\rm opp}\big)\psi\right\|
             \le C_{f,\psi}\epsilon\sqrt{\log(2/\epsilon)} .           \tag{4}
$$
$H_c^{\rm opp}$ 为反向光面荷，它对固定平移光滑向量给普通向量。合并 (3)、(4) 和 05 大推进 (3) 的 $T_{00}^M=L_f-\mathcal U_f$ 得 (1)。

**范围。** (1) 未对任意紧能带单位球给出统一速率。它允许另一槽的 $N_\epsilon^{1/2}$ 范数随 $\epsilon$ 增长至 $O(\epsilon^{-1/2})$，仍有趋零的误差。
