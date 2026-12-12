# 长零线窗的能带算子下盖

**ising-05，Lacia，候选证明。** 固定任意实际切线。只用本端[实时间换回 (5) 后](pulse.md#读回中间网)的单位计算、[零时分解 (3)](../boost/limit.md)、[势的型界 (1)](../boost/potential.md)、[收缩纵条 (1)](narrow.md)及其候选输入。无需原子或中间波假设。记 $E_H=\mathbf1_{A\le H}$ 为物理能带，$H>0$。在此带上以点型积分定义
$$
       S_R(\chi,\zeta)=
         E_H \iint\chi(v/R)\zeta(y)
                    T^M_{vv}(0,v,y)\,dv\,dy\ E_H ,
                \qquad R\ge1 .
$$
$\chi,\zeta$ 为实光滑紧支窗。$a,b$ 分别为 $u,v$ 方向的正动量。$H_\zeta=b\int\zeta\,d\lambda$ 按实际光线荷的定位选择。

## 结论

任意非负 $\chi,\zeta$ 有
$$
 \boxed{\quad
     -C R^{-4/11}E_H
       \ \le S_R(\chi,\zeta)\le\
         \|\chi\|_\infty E_H H_\zeta E_H+C R^{-4/11}E_H .
        \quad}                                                       \tag{1}
$$
常数只需能带、窗及上游统一常数。并且对任意符号的这两枚窗，
$$
             S_R(\chi,\zeta)\xrightarrow[R\to\infty]{\rm strong}
                           \chi(0)E_H H_\zeta E_H .                 \tag{2}
$$
(2) 只保证作用于每个固定位于能带中的向量。(1) 则适用于随 $R$ 变化的向量。上盖中的横向局域算子不能用 (2) 对变化向量直接代替。这里是发散宽度的窗，未推得固定宽度的零线能量正性。

## 选择辅助单位

取 $L=R^{13/11}$。临时由原网作 $W_{1/L}$ 到另一单位的网，令 $w=W_{1/L}\psi$，$\psi=E_H\psi$。$w$ 的能量仍至多 $H$。在临时网取
$$
             f(x,y)=\chi(x/(\sqrt2 R))\zeta(y/L).
$$
按[势的估计 (5)](pulse.md#消去势)，$c_1(f)\lesssim L/R,\ c_2(f)\lesssim\sqrt L R^{-3/2}$。在势的型界取高度 $(LR)^{1/4}$ 便得
$$
         |\langle w,\mathcal U_f w\rangle|
                       \le C_{H,\chi,\zeta}L^{3/4}R^{-5/4}\|\psi\|^2.
$$
再由[实时间换回](pulse.md#读回中间网)，把 $T_{00}^M(f,0)$ 配对换成原网的 $S_R/\sqrt2$。两份次要分量多付 $C R/L^2$，把 $u=-v/L^2$ 置零多付 $CR^2/L^2$，均由原网的共同能带及点型一次导数控制。故
$$
 \boxed{\quad
  \left|\langle \psi,S_R(\chi,\zeta)\psi\rangle
          -\sqrt2\langle w,L_f w\rangle\right|
       \le C_{H,\chi,\zeta}
           (L^{3/4}R^{-5/4}+R^2/L^2)\|\psi\|^2
       \le C'R^{-4/11}\|\psi\|^2 .
       \quad}                                                       \tag{3}
$$
这说明下盖，且对一般实窗可用极化或自伴型对偶得到算子范数误差。由
$\sqrt2 W_{1/L}^* A W_{1/L}=b+L^{-2}a$，立刻还有
$$
         S_R(\chi,\zeta)\le
       \|\chi\|_\infty\|\zeta\|_\infty E_H b E_H+C R^{-4/11}E_H
$$
对非负窗成立。

## 强极限与局域上盖

令 $I=D A^{-1/2}$ 在真空补零，$\epsilon=1/L$，$B_\epsilon$ 为原网的推进。将 (3) 中真面算子按普通单位搬回，令 $D_L=b+L^{-2}a$，则给出如下算子范数等式，
$$
   S_R(\chi,\zeta)=
       E_H\sqrt{D_L}\ B_\epsilon I^*
          \chi\big(x/(\sqrt2 R/L)\big)\zeta(y)
                 I B_\epsilon^*\sqrt{D_L}E_H+O(R^{-4/11}).
$$
$\sqrt{D_L}E_H$ 在范数中趋 $\sqrt b\,E_H$。原网纵窗的宽度 $d=\sqrt2 R/L$ 趋零且 $\epsilon/d^2=L/(2R^2)\to0$。由[收缩纵条 (1)](narrow.md)中对连续窗的结论即得 (2)。取 $\gamma$ 为非负光滑紧支偶窗，在零邻域恒一，沿正半轴单调递减，且在 $\operatorname{supp}\chi$ 上恒一。$\gamma(\cdot/2)-\gamma\ge0$。对相邻二幂差用 (3) 的下盖，
$$
       S_{2R}(\gamma,\zeta)-S_R(\gamma,\zeta)
                                       \ge -C R^{-4/11}E_H .
$$
从 $R$ 起求和，再用 (2) 给
$S_R(\gamma,\zeta)\le E_HH_\zeta E_H+C'R^{-4/11} E_H$。最后对
$\|\chi\|_\infty\gamma-\chi\ge0$ 用下盖即得 (1)。

特别地，若 $\gamma(v/B)-\gamma(v/R)$ 为任意一段由两层形成的非负宽窗，$B\ge R$，则 (1) 的上盖及下盖仍成立，误差仅用 $R$。只须从 $R$ 开始逐二幂求和，末次倍率在 $[1,2]$，所需各阶常数一致。上盖可直接用外窗上盖减内窗下盖。

## 关于中间响应

在[实时间检验 (2)](pulse.md)取两层宽窗时，由本页得到上盖为中间波上的 $H_\zeta$ 加一致消失的误差。该算子在单点模型中正是所标光能量乘所见位置的剖面。这与该稿所需正量还相容。为了由此否定 (2)，仍须比整线荷更小的上盖。
